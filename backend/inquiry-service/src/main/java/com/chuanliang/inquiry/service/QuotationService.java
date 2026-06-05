package com.chuanliang.inquiry.service;

import com.chuanliang.common.exception.BusinessException;
import com.chuanliang.common.util.BusinessNoGenerator;
import com.chuanliang.inquiry.entity.Quotation;
import com.chuanliang.inquiry.entity.SalesContract;
import com.chuanliang.inquiry.repository.QuotationRepository;
import com.chuanliang.inquiry.repository.SalesContractRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDate;
import java.util.Collections;
import java.util.List;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class QuotationService {

    private final QuotationRepository quotationRepository;
    private final SalesContractRepository salesContractRepository;
    private final BusinessNoGenerator businessNoGenerator;

    /**
     * Create a quotation manually.
     */
    public Quotation createQuotation(Quotation quotation) {
        String quotationNo = businessNoGenerator.generateBusinessNo("QT");
        quotation.setQuotationNo(quotationNo);
        if (quotation.getStatus() == null) {
            quotation.setStatus("DRAFT");
        }
        Quotation saved = quotationRepository.save(quotation);
        log.info("Created quotation: {}", quotationNo);
        return saved;
    }

    /**
     * List quotations with optional filters.
     */
    @Transactional(readOnly = true)
    public Page<Quotation> listQuotations(Long customerId, String status, Pageable pageable) {
        if (customerId != null && status != null) {
            return quotationRepository.findByCustomerIdAndStatus(customerId, status, pageable);
        } else if (customerId != null) {
            return quotationRepository.findByCustomerId(customerId, pageable);
        } else if (status != null) {
            return quotationRepository.findByStatus(status, pageable);
        }
        return quotationRepository.findAll(pageable);
    }

    /**
     * Get quotation detail by quotation number.
     */
    @Transactional(readOnly = true)
    public Quotation getByQuotationNo(String quotationNo) {
        return quotationRepository.findByQuotationNo(quotationNo)
                .orElseThrow(() -> new BusinessException(404, "Quotation not found: " + quotationNo));
    }

    /**
     * Get history prices for a customer and HS code.
     * Returns past quotations with the same HS code.
     * Stub: returns empty list — full implementation requires inquiry/HS code linkage.
     */
    @Transactional(readOnly = true)
    public List<Quotation> getHistoryPrices(Long customerId, String hsCode) {
        log.info("Fetching history prices for customerId={}, hsCode={} — stub, returning empty list", customerId, hsCode);
        return Collections.emptyList();
    }

    /**
     * Send quotation to customer (stub — logs the action).
     */
    public void sendToCustomer(Long quotationId) {
        Quotation quotation = quotationRepository.findById(quotationId)
                .orElseThrow(() -> new BusinessException(404, "Quotation not found: " + quotationId));
        quotation.setStatus("SUBMITTED");
        quotationRepository.save(quotation);
        log.info("Quotation {} sent to customer {} (stub)", quotation.getQuotationNo(), quotation.getCustomerId());
    }

    /**
     * Convert a quotation to a sales contract.
     */
    public SalesContract convertToContract(Long quotationId) {
        Quotation quotation = quotationRepository.findById(quotationId)
                .orElseThrow(() -> new BusinessException(404, "Quotation not found: " + quotationId));

        String contractNo = businessNoGenerator.generateBusinessNo("SC");
        SalesContract contract = SalesContract.builder()
                .contractNo(contractNo)
                .quotationId(quotation.getId())
                .customerId(quotation.getCustomerId())
                .contractAmount(quotation.getTotalAmount())
                .currency(quotation.getCurrency())
                .effectiveDate(LocalDate.now())
                .expiryDate(quotation.getValidUntil())
                .businessScope(quotation.getContent())
                .status("DRAFT")
                .build();

        SalesContract saved = salesContractRepository.save(contract);

        // Update quotation status to CONVERTED
        quotation.setStatus("CONVERTED");
        quotationRepository.save(quotation);

        log.info("Converted quotation {} to contract {}", quotation.getQuotationNo(), contractNo);
        return saved;
    }
}
