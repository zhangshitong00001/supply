package com.chuanliang.operation.service;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.common.util.BusinessNoGenerator;
import com.chuanliang.operation.dto.*;
import com.chuanliang.operation.entity.*;
import com.chuanliang.operation.repository.*;
import jakarta.persistence.criteria.Predicate;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class BusinessOrderService {

    private final BusinessOrderRepository businessOrderRepository;
    private final BusinessTimelineRepository businessTimelineRepository;
    private final InternationalTransportRepository internationalTransportRepository;
    private final DomesticTransportRepository domesticTransportRepository;
    private final CustomsDeclarationRepository customsDeclarationRepository;
    private final WarehouseRecordRepository warehouseRecordRepository;
    private final CertificateRecordRepository certificateRecordRepository;
    private final AttachmentRepository attachmentRepository;

    public BusinessOrderResponse createOrder(BusinessOrderCreateRequest req) {
        String businessNo = BusinessNoGenerator.generateBusinessNo("BO");
        log.info("Creating business order: businessNo={}, type={}", businessNo, req.getBusinessType());

        BusinessOrder order = BusinessOrder.builder()
                .businessNo(businessNo)
                .contractId(req.getContractId())
                .customerId(req.getCustomerId())
                .inquiryIds(req.getInquiryIds())
                .quotationId(req.getQuotationId())
                .businessType(req.getBusinessType())
                .productName(req.getProductName())
                .productNameEn(req.getProductNameEn())
                .hsCode(req.getHsCode())
                .quantity(req.getQuantity())
                .unit(req.getUnit())
                .grossWeight(req.getGrossWeight())
                .netWeight(req.getNetWeight())
                .volume(req.getVolume())
                .packageCount(req.getPackageCount())
                .packageType(req.getPackageType())
                .containerType(req.getContainerType())
                .containerNo(req.getContainerNo())
                .originCountry(req.getOriginCountry())
                .destinationCountry(req.getDestinationCountry())
                .portOfLoading(req.getPortOfLoading())
                .portOfDischarge(req.getPortOfDischarge())
                .isAgentPurchase(req.getIsAgentPurchase() != null ? req.getIsAgentPurchase() : false)
                .needForeignExchange(req.getNeedForeignExchange() != null ? req.getNeedForeignExchange() : false)
                .needSalesInvoice(req.getNeedSalesInvoice() != null ? req.getNeedSalesInvoice() : false)
                .operatorId(req.getOperatorId())
                .remark(req.getRemark())
                .status("CREATED")
                .currentNode("ORDER_CREATED")
                .isArchived(false)
                .build();

        BusinessOrder saved = businessOrderRepository.save(order);

        // Create initial timeline entry
        BusinessTimeline timeline = BusinessTimeline.builder()
                .businessNo(businessNo)
                .nodeType("ORDER_CREATED")
                .nodeStatus("COMPLETED")
                .operatorId(req.getOperatorId())
                .comment("Business order created")
                .build();
        businessTimelineRepository.save(timeline);

        log.info("Business order created successfully: businessNo={}", businessNo);
        return toResponse(saved);
    }

    @Transactional(readOnly = true)
    public BusinessOrderResponse getOrder(String businessNo) {
        BusinessOrder order = businessOrderRepository.findByBusinessNo(businessNo)
                .orElseThrow(() -> new RuntimeException("Business order not found: " + businessNo));
        return toResponse(order);
    }

    @Transactional(readOnly = true)
    public BusinessOrderDetailResponse getOrderDetail(String businessNo) {
        BusinessOrder order = businessOrderRepository.findByBusinessNo(businessNo)
                .orElseThrow(() -> new RuntimeException("Business order not found: " + businessNo));

        List<BusinessTimeline> timeline = businessTimelineRepository.findByBusinessNoOrderByCreatedAtAsc(businessNo);
        List<InternationalTransport> intlTransports = internationalTransportRepository.findByBusinessNo(businessNo);
        List<DomesticTransport> domesticTransports = domesticTransportRepository.findByBusinessNo(businessNo);
        List<CustomsDeclaration> customsDeclarations = customsDeclarationRepository.findByBusinessNo(businessNo);
        List<WarehouseRecord> warehouseRecords = warehouseRecordRepository.findByBusinessNo(businessNo);
        List<CertificateRecord> certificateRecords = certificateRecordRepository.findByBusinessNo(businessNo);
        List<Attachment> attachments = attachmentRepository.findByBusinessNo(businessNo);

        return BusinessOrderDetailResponse.builder()
                .orderInfo(toResponse(order))
                .timeline(timeline)
                .internationalTransports(intlTransports)
                .domesticTransports(domesticTransports)
                .customsDeclarations(customsDeclarations)
                .warehouseRecords(warehouseRecords)
                .certificateRecords(certificateRecords)
                .attachments(attachments)
                .build();
    }

    @Transactional(readOnly = true)
    public PageResult<BusinessOrderResponse> listOrders(BusinessOrderQueryRequest query, Pageable pageable) {
        Specification<BusinessOrder> spec = buildSpecification(query);
        Page<BusinessOrder> page = businessOrderRepository.findAll(spec, pageable);
        return PageResult.of(page.map(this::toResponse));
    }

    public BusinessOrderResponse updateOrderStatus(String businessNo, String newStatus) {
        BusinessOrder order = businessOrderRepository.findByBusinessNo(businessNo)
                .orElseThrow(() -> new RuntimeException("Business order not found: " + businessNo));

        String oldStatus = order.getStatus();
        if (!isValidStatusTransition(oldStatus, newStatus)) {
            throw new IllegalArgumentException(
                    String.format("Invalid status transition from %s to %s", oldStatus, newStatus));
        }

        order.setStatus(newStatus);
        order.setCurrentNode(newStatus);
        if ("COMPLETED".equals(newStatus) || "CANCELLED".equals(newStatus)) {
            order.setCompletedAt(LocalDateTime.now());
        }
        businessOrderRepository.save(order);

        // Add timeline entry
        BusinessTimeline timeline = BusinessTimeline.builder()
                .businessNo(businessNo)
                .nodeType(newStatus)
                .nodeStatus("COMPLETED")
                .comment("Status changed from " + oldStatus + " to " + newStatus)
                .build();
        businessTimelineRepository.save(timeline);

        log.info("Business order status updated: businessNo={}, {} -> {}", businessNo, oldStatus, newStatus);
        return toResponse(order);
    }

    @Transactional(readOnly = true)
    public WorkbenchDataResponse getWorkbenchData() {
        long pendingCount = businessOrderRepository.countByStatus("CREATED")
                + businessOrderRepository.countByStatus("PROCESSING");
        long abnormalCount = businessOrderRepository.countAbnormal();
        long newInquiryCount = 0; // This would query the inquiry service in a real microservice setup

        // Get recent orders: use statuses that indicate active work
        List<BusinessOrderResponse> recentOrders = businessOrderRepository
                .findByStatuses(List.of("CREATED", "PROCESSING"), Pageable.ofSize(10))
                .map(this::toResponse)
                .getContent();

        return WorkbenchDataResponse.builder()
                .pendingCount(pendingCount)
                .abnormalCount(abnormalCount)
                .overdueCount(0) // Needs business logic for overdue detection
                .newInquiryCount(newInquiryCount)
                .recentOrders(recentOrders)
                .build();
    }

    @Transactional(readOnly = true)
    public List<BusinessOrderResponse> getReminders(Long operatorId) {
        // Return pending tasks for the given operator
        Page<BusinessOrder> page = businessOrderRepository.findByOperatorId(operatorId, Pageable.ofSize(20));
        return page.map(this::toResponse).getContent();
    }

    @Transactional(readOnly = true)
    public List<BusinessTimeline> getTimeline(String businessNo) {
        return businessTimelineRepository.findByBusinessNoOrderByCreatedAtAsc(businessNo);
    }

    // --- Private helpers ---

    private Specification<BusinessOrder> buildSpecification(BusinessOrderQueryRequest query) {
        return (root, cq, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            // Soft delete filter
            predicates.add(cb.equal(root.get("isDeleted"), false));

            if (query.getStatus() != null && !query.getStatus().isBlank()) {
                predicates.add(cb.equal(root.get("status"), query.getStatus()));
            }
            if (query.getCustomerId() != null) {
                predicates.add(cb.equal(root.get("customerId"), query.getCustomerId()));
            }
            if (query.getOperatorId() != null) {
                predicates.add(cb.equal(root.get("operatorId"), query.getOperatorId()));
            }
            if (query.getBusinessType() != null && !query.getBusinessType().isBlank()) {
                predicates.add(cb.equal(root.get("businessType"), query.getBusinessType()));
            }
            if (query.getStartDate() != null) {
                predicates.add(cb.greaterThanOrEqualTo(root.get("createdAt"), query.getStartDate().atStartOfDay()));
            }
            if (query.getEndDate() != null) {
                predicates.add(cb.lessThanOrEqualTo(root.get("createdAt"), query.getEndDate().plusDays(1).atStartOfDay()));
            }
            if (query.getKeyword() != null && !query.getKeyword().isBlank()) {
                String keyword = "%" + query.getKeyword().toLowerCase() + "%";
                Predicate businessNoLike = cb.like(cb.lower(root.get("businessNo")), keyword);
                Predicate productNameLike = cb.like(cb.lower(root.get("productName")), keyword);
                predicates.add(cb.or(businessNoLike, productNameLike));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };
    }

    private boolean isValidStatusTransition(String current, String target) {
        // Define valid transitions
        return switch (current) {
            case "CREATED" ->
                    List.of("PROCESSING", "CANCELLED").contains(target);
            case "PROCESSING" ->
                    List.of("PENDING_APPROVAL", "ABNORMAL", "COMPLETED", "CANCELLED").contains(target);
            case "PENDING_APPROVAL" ->
                    List.of("PROCESSING", "COMPLETED", "CANCELLED").contains(target);
            case "ABNORMAL" ->
                    List.of("PROCESSING", "CANCELLED").contains(target);
            default -> false;
        };
    }

    private BusinessOrderResponse toResponse(BusinessOrder order) {
        if (order == null) return null;
        return BusinessOrderResponse.builder()
                .id(order.getId())
                .businessNo(order.getBusinessNo())
                .contractId(order.getContractId())
                .customerId(order.getCustomerId())
                .inquiryIds(order.getInquiryIds())
                .quotationId(order.getQuotationId())
                .businessType(order.getBusinessType())
                .productName(order.getProductName())
                .productNameEn(order.getProductNameEn())
                .hsCode(order.getHsCode())
                .quantity(order.getQuantity())
                .unit(order.getUnit())
                .grossWeight(order.getGrossWeight())
                .netWeight(order.getNetWeight())
                .volume(order.getVolume())
                .packageCount(order.getPackageCount())
                .packageType(order.getPackageType())
                .containerType(order.getContainerType())
                .containerNo(order.getContainerNo())
                .originCountry(order.getOriginCountry())
                .destinationCountry(order.getDestinationCountry())
                .portOfLoading(order.getPortOfLoading())
                .portOfDischarge(order.getPortOfDischarge())
                .isAgentPurchase(order.getIsAgentPurchase())
                .needForeignExchange(order.getNeedForeignExchange())
                .needSalesInvoice(order.getNeedSalesInvoice())
                .status(order.getStatus())
                .currentNode(order.getCurrentNode())
                .operatorId(order.getOperatorId())
                .completedAt(order.getCompletedAt())
                .isArchived(order.getIsArchived())
                .remark(order.getRemark())
                .createdAt(order.getCreatedAt())
                .updatedAt(order.getUpdatedAt())
                .build();
    }
}
