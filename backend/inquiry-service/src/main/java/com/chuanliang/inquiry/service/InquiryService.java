package com.chuanliang.inquiry.service;

import com.chuanliang.common.exception.BusinessException;
import com.chuanliang.common.util.BusinessNoGenerator;
import com.chuanliang.inquiry.entity.InquiryDetail;
import com.chuanliang.inquiry.entity.InquiryOrder;
import com.chuanliang.inquiry.entity.Quotation;
import com.chuanliang.inquiry.repository.InquiryDetailRepository;
import com.chuanliang.inquiry.repository.InquiryOrderRepository;
import com.chuanliang.inquiry.repository.QuotationRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class InquiryService {

    private final InquiryOrderRepository inquiryOrderRepository;
    private final InquiryDetailRepository inquiryDetailRepository;
    private final QuotationRepository quotationRepository;
    private final BusinessNoGenerator businessNoGenerator;

    /**
     * Create a new inquiry order with auto-generated inquiry number.
     */
    public InquiryOrder createInquiry(InquiryOrder request) {
        String inquiryNo = businessNoGenerator.generateBusinessNo("IN");
        request.setInquiryNo(inquiryNo);
        if (request.getStatus() == null) {
            request.setStatus("PENDING");
        }
        InquiryOrder saved = inquiryOrderRepository.save(request);
        log.info("Created inquiry order: {}", inquiryNo);
        return saved;
    }

    /**
     * List inquiry orders with optional filters.
     */
    @Transactional(readOnly = true)
    public Page<InquiryOrder> listInquiries(String keyword, String status, Long customerId, Pageable pageable) {
        if (customerId != null && status != null) {
            return inquiryOrderRepository.findByCustomerIdAndStatus(customerId, status, pageable);
        } else if (customerId != null) {
            return inquiryOrderRepository.findByCustomerId(customerId, pageable);
        } else if (status != null) {
            return inquiryOrderRepository.findByStatus(status, pageable);
        }
        return inquiryOrderRepository.findAll(pageable);
    }

    /**
     * Get inquiry order detail by inquiry number.
     */
    @Transactional(readOnly = true)
    public InquiryOrder getByInquiryNo(String inquiryNo) {
        return inquiryOrderRepository.findByInquiryNo(inquiryNo)
                .orElseThrow(() -> new BusinessException(404, "Inquiry not found: " + inquiryNo));
    }

    /**
     * Get inquiry order with its detail segments.
     */
    @Transactional(readOnly = true)
    public InquiryOrder getInquiryWithDetails(String inquiryNo) {
        InquiryOrder inquiry = getByInquiryNo(inquiryNo);
        List<InquiryDetail> details = inquiryDetailRepository.findByInquiryId(inquiry.getId());
        log.debug("Loaded inquiry {} with {} detail segments", inquiryNo, details.size());
        return inquiry;
    }

    /**
     * Reply to an inquiry by adding a detail segment (e.g., quote for a specific segment).
     */
    public InquiryDetail replyInquiry(Long inquiryId, InquiryDetail detail) {
        InquiryOrder inquiry = inquiryOrderRepository.findById(inquiryId)
                .orElseThrow(() -> new BusinessException(404, "Inquiry not found: " + inquiryId));
        detail.setInquiryId(inquiryId);
        InquiryDetail saved = inquiryDetailRepository.save(detail);
        // Update inquiry status to QUOTING if currently PENDING
        if ("PENDING".equals(inquiry.getStatus())) {
            inquiry.setStatus("QUOTING");
            inquiryOrderRepository.save(inquiry);
        }
        log.info("Added inquiry detail {} to inquiry {}", saved.getId(), inquiry.getInquiryNo());
        return saved;
    }

    /**
     * Convert an inquiry to a quotation.
     */
    public Quotation convertToQuotation(Long inquiryId) {
        InquiryOrder inquiry = inquiryOrderRepository.findById(inquiryId)
                .orElseThrow(() -> new BusinessException(404, "Inquiry not found: " + inquiryId));

        List<InquiryDetail> details = inquiryDetailRepository.findByInquiryId(inquiryId);

        String quotationNo = businessNoGenerator.generateBusinessNo("QT");
        BigDecimal totalAmount = details.stream()
                .map(d -> d.getPriceAmount() != null ? d.getPriceAmount() : BigDecimal.ZERO)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        Quotation quotation = Quotation.builder()
                .quotationNo(quotationNo)
                .customerId(inquiry.getCustomerId())
                .inquiryIds("[\"" + inquiry.getInquiryNo() + "\"]")
                .totalAmount(totalAmount)
                .currency("CNY")
                .validUntil(LocalDate.now().plusDays(30))
                .status("DRAFT")
                .salesId(inquiry.getSalesId())
                .content(buildQuotationContent(inquiry, details))
                .build();

        Quotation saved = quotationRepository.save(quotation);

        // Update inquiry status to QUOTED
        inquiry.setStatus("QUOTED");
        inquiryOrderRepository.save(inquiry);

        log.info("Converted inquiry {} to quotation {}", inquiry.getInquiryNo(), quotationNo);
        return saved;
    }

    /**
     * Send inquiry to operator by updating the operatorId on relevant detail records.
     */
    public void sendToOperator(Long inquiryId, Long operatorId) {
        List<InquiryDetail> details = inquiryDetailRepository.findByInquiryId(inquiryId);
        for (InquiryDetail detail : details) {
            detail.setOperatorId(operatorId);
            inquiryDetailRepository.save(detail);
        }
        log.info("Sent inquiry {} details to operator {}", inquiryId, operatorId);
    }

    /**
     * Send SMS notification to suppliers (stub — logs the action).
     */
    public void notifySuppliers(Long inquiryId) {
        InquiryOrder inquiry = inquiryOrderRepository.findById(inquiryId)
                .orElseThrow(() -> new BusinessException(404, "Inquiry not found: " + inquiryId));
        log.info("Suppliers notified for inquiry {} (customerId={}, inquiryNo={}) — SMS stub",
                inquiryId, inquiry.getCustomerId(), inquiry.getInquiryNo());
    }

    /**
     * Build a JSON content string for the quotation from inquiry and details.
     */
    private String buildQuotationContent(InquiryOrder inquiry, List<InquiryDetail> details) {
        StringBuilder sb = new StringBuilder();
        sb.append("{\"inquiryNo\":\"").append(inquiry.getInquiryNo()).append("\",");
        sb.append("\"productName\":\"").append(inquiry.getProductName() != null ? inquiry.getProductName() : "").append("\",");
        sb.append("\"transportMode\":\"").append(inquiry.getTransportMode() != null ? inquiry.getTransportMode() : "").append("\",");
        sb.append("\"segments\":[");
        for (int i = 0; i < details.size(); i++) {
            if (i > 0) sb.append(",");
            sb.append("{\"type\":\"").append(details.get(i).getSegmentType()).append("\",");
            sb.append("\"price\":").append(details.get(i).getPriceAmount()).append("}");
        }
        sb.append("]}");
        return sb.toString();
    }

    /**
     * Get detail records for an inquiry.
     */
    @Transactional(readOnly = true)
    public List<InquiryDetail> getInquiryDetails(Long inquiryId) {
        return inquiryDetailRepository.findByInquiryId(inquiryId);
    }
}
