package com.chuanliang.customer.service;

import com.chuanliang.customer.dto.CustomerCreateRequest;
import com.chuanliang.customer.dto.CustomerResponse;
import com.chuanliang.customer.dto.CustomerUpdateRequest;
import com.chuanliang.customer.entity.CustomerFinance;
import com.chuanliang.customer.entity.CustomerInfo;
import com.chuanliang.customer.repository.CustomerFinanceRepository;
import com.chuanliang.customer.repository.CustomerInfoRepository;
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
public class CustomerService {

    private final CustomerInfoRepository customerInfoRepository;
    private final CustomerFinanceRepository customerFinanceRepository;

    public CustomerResponse createCustomer(CustomerCreateRequest req) {
        log.info("Creating customer: {}", req.getNameCn());

        // Generate customer number
        String customerNo = generateCustomerNo();

        // Build and save CustomerInfo
        CustomerInfo info = CustomerInfo.builder()
                .customerNo(customerNo)
                .nameCn(req.getNameCn())
                .nameEn(req.getNameEn())
                .creditCode(req.getCreditCode())
                .customsCode(req.getCustomsCode())
                .inspectionCode(req.getInspectionCode())
                .contactPerson(req.getContactPerson())
                .contactPhone(req.getContactPhone())
                .contactEmail(req.getContactEmail())
                .address(req.getAddress())
                .customerLevel(StringUtils.hasText(req.getCustomerLevel()) ? req.getCustomerLevel() : "C")
                .businessScope(req.getBusinessScope())
                .systemAccess(req.getSystemAccess())
                .isActive(req.getIsActive() != null ? req.getIsActive() : true)
                .build();

        info = customerInfoRepository.save(info);
        log.debug("Saved CustomerInfo with id: {}", info.getId());

        // Build and save CustomerFinance if provided
        CustomerFinance finance = null;
        if (req.getFinance() != null) {
            finance = CustomerFinance.builder()
                    .customerId(info.getId())
                    .invoiceTitle(req.getFinance().getInvoiceTitle())
                    .taxNo(req.getFinance().getTaxNo())
                    .bankName(req.getFinance().getBankName())
                    .bankAccount(req.getFinance().getBankAccount())
                    .contractValidity(req.getFinance().getContractValidity())
                    .creditLimit(req.getFinance().getCreditLimit())
                    .releasePermission(req.getFinance().getReleasePermission())
                    .build();

            finance = customerFinanceRepository.save(finance);
            log.debug("Saved CustomerFinance with id: {}", finance.getId());
        }

        log.info("Customer created successfully: {} ({})", customerNo, info.getId());
        return CustomerResponse.from(info, finance);
    }

    @Transactional(readOnly = true)
    public CustomerResponse getCustomer(Long id) {
        log.info("Fetching customer by id: {}", id);

        CustomerInfo info = customerInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Customer not found with id: " + id));

        CustomerFinance finance = customerFinanceRepository.findByCustomerId(id)
                .orElse(null);

        return CustomerResponse.from(info, finance);
    }

    @Transactional(readOnly = true)
    public CustomerResponse getCustomerByNo(String customerNo) {
        log.info("Fetching customer by number: {}", customerNo);

        CustomerInfo info = customerInfoRepository.findByCustomerNo(customerNo)
                .orElseThrow(() -> new RuntimeException("Customer not found with number: " + customerNo));

        CustomerFinance finance = customerFinanceRepository.findByCustomerId(info.getId())
                .orElse(null);

        return CustomerResponse.from(info, finance);
    }

    public CustomerResponse updateCustomer(Long id, CustomerUpdateRequest req) {
        log.info("Updating customer with id: {}", id);

        CustomerInfo info = customerInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Customer not found with id: " + id));

        // Update CustomerInfo fields if provided
        if (StringUtils.hasText(req.getNameCn())) {
            info.setNameCn(req.getNameCn());
        }
        if (req.getNameEn() != null) {
            info.setNameEn(req.getNameEn());
        }
        if (req.getCreditCode() != null) {
            info.setCreditCode(req.getCreditCode());
        }
        if (req.getCustomsCode() != null) {
            info.setCustomsCode(req.getCustomsCode());
        }
        if (req.getInspectionCode() != null) {
            info.setInspectionCode(req.getInspectionCode());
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
        if (StringUtils.hasText(req.getCustomerLevel())) {
            info.setCustomerLevel(req.getCustomerLevel());
        }
        if (req.getBusinessScope() != null) {
            info.setBusinessScope(req.getBusinessScope());
        }
        if (req.getSystemAccess() != null) {
            info.setSystemAccess(req.getSystemAccess());
        }
        if (req.getIsActive() != null) {
            info.setIsActive(req.getIsActive());
        }

        info = customerInfoRepository.save(info);

        // Update finance info if any finance field is provided
        CustomerFinance finance = customerFinanceRepository.findByCustomerId(id)
                .orElse(null);

        boolean hasFinanceUpdate = req.getInvoiceTitle() != null
                || req.getTaxNo() != null
                || req.getBankName() != null
                || req.getBankAccount() != null
                || req.getContractValidity() != null
                || req.getCreditLimit() != null
                || req.getReleasePermission() != null;

        if (hasFinanceUpdate) {
            if (finance == null) {
                finance = CustomerFinance.builder()
                        .customerId(id)
                        .build();
            }

            if (req.getInvoiceTitle() != null) {
                finance.setInvoiceTitle(req.getInvoiceTitle());
            }
            if (req.getTaxNo() != null) {
                finance.setTaxNo(req.getTaxNo());
            }
            if (req.getBankName() != null) {
                finance.setBankName(req.getBankName());
            }
            if (req.getBankAccount() != null) {
                finance.setBankAccount(req.getBankAccount());
            }
            if (req.getContractValidity() != null) {
                finance.setContractValidity(req.getContractValidity());
            }
            if (req.getCreditLimit() != null) {
                finance.setCreditLimit(req.getCreditLimit());
            }
            if (req.getReleasePermission() != null) {
                finance.setReleasePermission(req.getReleasePermission());
            }

            finance = customerFinanceRepository.save(finance);
        }

        log.info("Customer updated successfully: id={}", id);
        return CustomerResponse.from(info, finance);
    }

    @Transactional(readOnly = true)
    public Page<CustomerResponse> listCustomers(String keyword, String level, Pageable pageable) {
        log.info("Listing customers: keyword={}, level={}, page={}, size={}",
                keyword, level, pageable.getPageNumber(), pageable.getPageSize());

        Specification<CustomerInfo> spec = (root, query, cb) -> {
            List<Predicate> predicates = new ArrayList<>();

            // Exclude soft-deleted records
            predicates.add(cb.isFalse(root.get("isDeleted")));

            if (StringUtils.hasText(keyword)) {
                String pattern = "%" + keyword.toLowerCase() + "%";
                predicates.add(cb.or(
                        cb.like(cb.lower(root.get("nameCn")), pattern),
                        cb.like(cb.lower(root.get("nameEn")), pattern),
                        cb.like(cb.lower(root.get("customerNo")), pattern),
                        cb.like(cb.lower(root.get("creditCode")), pattern)
                ));
            }

            if (StringUtils.hasText(level)) {
                predicates.add(cb.equal(root.get("customerLevel"), level));
            }

            return cb.and(predicates.toArray(new Predicate[0]));
        };

        Page<CustomerInfo> infoPage = customerInfoRepository.findAll(spec, pageable);

        return infoPage.map(info -> {
            CustomerFinance finance = customerFinanceRepository.findByCustomerId(info.getId())
                    .orElse(null);
            return CustomerResponse.from(info, finance);
        });
    }

    public void deleteCustomer(Long id) {
        log.info("Soft-deleting customer with id: {}", id);

        CustomerInfo info = customerInfoRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Customer not found with id: " + id));

        info.setIsDeleted(true);
        customerInfoRepository.save(info);

        log.info("Customer soft-deleted: id={}", id);
    }

    @Transactional(readOnly = true)
    public CustomerFinance getFinance(Long customerId) {
        log.info("Fetching finance info for customer: {}", customerId);
        return customerFinanceRepository.findByCustomerId(customerId)
                .orElseThrow(() -> new RuntimeException("Finance info not found for customer: " + customerId));
    }

    private String generateCustomerNo() {
        // Generate a customer number using UUID for uniqueness
        String uuidPart = UUID.randomUUID().toString().replace("-", "").substring(0, 12).toUpperCase();
        return "CUS" + uuidPart;
    }
}
