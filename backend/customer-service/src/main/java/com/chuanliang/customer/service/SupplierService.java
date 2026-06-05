package com.chuanliang.customer.service;

import com.chuanliang.customer.dto.SupplierCreateRequest;
import com.chuanliang.customer.dto.SupplierResponse;
import com.chuanliang.customer.dto.SupplierUpdateRequest;
import com.chuanliang.customer.entity.SupplierInfo;
import com.chuanliang.customer.repository.SupplierInfoRepository;
import jakarta.persistence.criteria.Predicate;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.domain.Specification;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class SupplierService {

    private final SupplierInfoRepository supplierInfoRepository;

    public SupplierResponse createSupplier(SupplierCreateRequest req) {
        log.info("Creating supplier: {}", req.getNameCn());

        String supplierNo = generateSupplierNo();

        SupplierInfo info = SupplierInfo.builder()
                .supplierNo(supplierNo)
                .supplierType(req.getSupplierType())
                .nameCn(req.getNameCn())
                .nameEn(req.getNameEn())
                .creditCode(req.getCreditCode())
                .contactPerson(req.getContactPerson())
                .contactPhone(req.getContactPhone())
                .contactEmail(req.getContactEmail())
                .address(req.getAddress())
                .serviceScope(req.getServiceScope())
                .isActive(req.getIsActive() != null ? req.getIsActive() : true)
                .build();

        info = supplierInfoRepository.save(info);
        log.info("Supplier created: {} ({})", supplierNo, info.getId());

        return SupplierResponse.from(info);
    }

    @Transactional(readOnly = true)
    public SupplierResponse getSupplier(Long id) {
        log.info("Fetching supplier by id: {}", id);

        SupplierInfo info = supplierInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Supplier not found with id: " + id));

        return SupplierResponse.from(info);
    }

    @Transactional(readOnly = true)
    public SupplierResponse getSupplierByNo(String supplierNo) {
        log.info("Fetching supplier by number: {}", supplierNo);

        SupplierInfo info = supplierInfoRepository.findBySupplierNo(supplierNo)
                .orElseThrow(() -> new RuntimeException("Supplier not found with number: " + supplierNo));

        return SupplierResponse.from(info);
    }

    public SupplierResponse updateSupplier(Long id, SupplierUpdateRequest req) {
        log.info("Updating supplier with id: {}", id);

        SupplierInfo info = supplierInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Supplier not found with id: " + id));

        if (StringUtils.hasText(req.getNameCn())) {
            info.setNameCn(req.getNameCn());
        }
        if (req.getNameEn() != null) {
            info.setNameEn(req.getNameEn());
        }
        if (req.getSupplierType() != null) {
            info.setSupplierType(req.getSupplierType());
        }
        if (req.getCreditCode() != null) {
            info.setCreditCode(req.getCreditCode());
        }
        if (req.getContactPerson() != null) {
            info.setContactPerson(req.getContactPerson());
        }
        if (req.getContactPhone() != null) {
            info.setContactPhone(req.getContactPhone());
        }
        if (req.getContactEmail() != null) {
            info.setContactEmail(req.getContactEmail());
        }
        if (req.getAddress() != null) {
            info.setAddress(req.getAddress());
        }
        if (req.getServiceScope() != null) {
            info.setServiceScope(req.getServiceScope());
        }
        if (req.getIsActive() != null) {
            info.setIsActive(req.getIsActive());
        }

        info = supplierInfoRepository.save(info);
        log.info("Supplier updated: id={}", id);

        return SupplierResponse.from(info);
    }

    @Transactional(readOnly = true)
    public Page<SupplierResponse> listSuppliers(String keyword, String supplierType, Pageable pageable) {
        log.info("Listing suppliers: keyword={}, type={}, page={}, size={}",
                keyword, supplierType, pageable.getPageNumber(), pageable.getPageSize());

        Specification<SupplierInfo> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            // Exclude soft-deleted records
            predicates.add(cb.isFalse(root.get("isDeleted")));

            if (StringUtils.hasText(keyword)) {
                String pattern = "%" + keyword.toLowerCase() + "%";
                predicates.add(cb.or(
                        cb.like(cb.lower(root.get("nameCn")), pattern),
                        cb.like(cb.lower(root.get("nameEn")), pattern),
                        cb.like(cb.lower(root.get("supplierNo")), pattern),
                        cb.like(cb.lower(root.get("contactPerson")), pattern)
                ));
            }

            if (StringUtils.hasText(supplierType)) {
                predicates.add(cb.like(cb.lower(root.get("supplierType")),
                        "%" + supplierType.toLowerCase() + "%"));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        Page<SupplierInfo> infoPage = supplierInfoRepository.findAll(spec, pageable);
        return infoPage.map(SupplierResponse::from);
    }

    public void deleteSupplier(Long id) {
        log.info("Soft-deleting supplier with id: {}", id);

        SupplierInfo info = supplierInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Supplier not found with id: " + id));

        info.setIsDeleted(true);
        supplierInfoRepository.save(info);

        log.info("Supplier soft-deleted: id={}", id);
    }

    private String generateSupplierNo() {
        String uuidPart = UUID.randomUUID().toString().replace("-", "").substring(0, 12).toUpperCase();
        return "SUP" + uuidPart;
    }
}
