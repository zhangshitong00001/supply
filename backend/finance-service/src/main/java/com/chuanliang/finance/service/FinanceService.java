package com.chuanliang.finance.service;

import com.chuanliang.common.exception.BusinessException;
import com.chuanliang.common.util.BusinessNoGenerator;
import com.chuanliang.finance.entity.AccountsPayable;
import com.chuanliang.finance.entity.AccountsReceivable;
import com.chuanliang.finance.entity.ForeignExchange;
import com.chuanliang.finance.repository.AccountsPayableRepository;
import com.chuanliang.finance.repository.AccountsReceivableRepository;
import com.chuanliang.finance.repository.ForeignExchangeRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDateTime;
import java.util.*;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class FinanceService {

    private final AccountsReceivableRepository receivableRepository;
    private final AccountsPayableRepository payableRepository;
    private final ForeignExchangeRepository foreignExchangeRepository;
    private final BusinessNoGenerator businessNoGenerator;

    // ============================================================
    // Accounts Receivable
    // ============================================================

    /**
     * Create a new accounts receivable record with auto-generated AR number
     * and price warning check.
     */
    public AccountsReceivable createReceivable(AccountsReceivable ar) {
        String arNo = businessNoGenerator.generateBusinessNo("AR");
        ar.setArNo(arNo);
        if (ar.getStatus() == null) {
            ar.setStatus("PENDING_ENTRY");
        }
        if (ar.getCollectedAmount() == null) {
            ar.setCollectedAmount(BigDecimal.ZERO);
        }

        checkPriceWarning(ar.getAmount(), ar.getContractPrice(), ar.getQuotationPrice(),
                "AR", arNo);

        AccountsReceivable saved = receivableRepository.save(ar);
        log.info("Created accounts receivable: {}", arNo);
        return saved;
    }

    /**
     * List accounts receivable with optional filters.
     */
    @Transactional(readOnly = true)
    public Page<AccountsReceivable> listReceivables(String status, Long customerId,
                                                     String businessNo, Pageable pageable) {
        if (businessNo != null) {
            return receivableRepository.findByBusinessNo(businessNo, pageable);
        } else if (customerId != null && status != null) {
            return receivableRepository.findByCustomerIdAndStatus(customerId, status, pageable);
        } else if (customerId != null) {
            return receivableRepository.findByCustomerId(customerId, pageable);
        } else if (status != null) {
            return receivableRepository.findByStatus(status, pageable);
        }
        return receivableRepository.findAll(pageable);
    }

    /**
     * Update accounts receivable status with state transition validation.
     */
    public AccountsReceivable updateReceivableStatus(Long id, String newStatus) {
        AccountsReceivable ar = receivableRepository.findById(id)
                .orElseThrow(() -> new BusinessException(404, "Accounts receivable not found: " + id));

        validateArStatusTransition(ar.getStatus(), newStatus);
        log.info("Updating AR {} status: {} -> {}", ar.getArNo(), ar.getStatus(), newStatus);

        ar.setStatus(newStatus);

        if ("INVOICED".equals(newStatus)) {
            ar.setInvoicedAt(LocalDateTime.now());
        } else if ("COLLECTED".equals(newStatus)) {
            ar.setCollectedAt(LocalDateTime.now());
            if (ar.getCollectedAmount().compareTo(BigDecimal.ZERO) == 0) {
                ar.setCollectedAmount(ar.getAmount());
            }
        }

        return receivableRepository.save(ar);
    }

    // ============================================================
    // Accounts Payable
    // ============================================================

    /**
     * Create a new accounts payable record with auto-generated AP number
     * and price warning check.
     */
    public AccountsPayable createPayable(AccountsPayable ap) {
        String apNo = businessNoGenerator.generateBusinessNo("AP");
        ap.setApNo(apNo);
        if (ap.getStatus() == null) {
            ap.setStatus("PENDING_ENTRY");
        }
        if (ap.getPaidAmount() == null) {
            ap.setPaidAmount(BigDecimal.ZERO);
        }

        checkPriceWarning(ap.getAmount(), ap.getContractPrice(), null,
                "AP", apNo);

        AccountsPayable saved = payableRepository.save(ap);
        log.info("Created accounts payable: {}", apNo);
        return saved;
    }

    /**
     * List accounts payable with optional filters.
     */
    @Transactional(readOnly = true)
    public Page<AccountsPayable> listPayables(String status, Long supplierId,
                                               String businessNo, Pageable pageable) {
        if (businessNo != null) {
            return payableRepository.findByBusinessNo(businessNo, pageable);
        } else if (supplierId != null) {
            return payableRepository.findBySupplierId(supplierId, pageable);
        } else if (status != null) {
            return payableRepository.findByStatus(status, pageable);
        }
        return payableRepository.findAll(pageable);
    }

    /**
     * Update accounts payable status with state transition validation.
     */
    public AccountsPayable updatePayableStatus(Long id, String newStatus) {
        AccountsPayable ap = payableRepository.findById(id)
                .orElseThrow(() -> new BusinessException(404, "Accounts payable not found: " + id));

        validateApStatusTransition(ap.getStatus(), newStatus);
        log.info("Updating AP {} status: {} -> {}", ap.getApNo(), ap.getStatus(), newStatus);

        ap.setStatus(newStatus);

        if ("INVOICED".equals(newStatus)) {
            ap.setInvoicedAt(LocalDateTime.now());
        } else if ("PAID".equals(newStatus)) {
            ap.setPaidAt(LocalDateTime.now());
            if (ap.getPaidAmount().compareTo(BigDecimal.ZERO) == 0) {
                ap.setPaidAmount(ap.getAmount());
            }
        }

        return payableRepository.save(ap);
    }

    // ============================================================
    // One-Key Copy: AP -> AR (★ key feature)
    // ============================================================

    /**
     * Copy an accounts payable to an accounts receivable with the same amount.
     * This is used when a paid supplier cost needs to be billed to the customer.
     */
    public AccountsReceivable copyPayableToReceivable(Long apId) {
        AccountsPayable ap = payableRepository.findById(apId)
                .orElseThrow(() -> new BusinessException(404, "Accounts payable not found: " + apId));

        String arNo = businessNoGenerator.generateBusinessNo("AR");
        AccountsReceivable ar = AccountsReceivable.builder()
                .arNo(arNo)
                .businessNo(ap.getBusinessNo())
                .customerId(ap.getSupplierId()) // supplier becomes the customer for billing
                .feeType(ap.getFeeType())
                .feeDescription(ap.getFeeDescription() != null
                        ? "COPY from AP " + ap.getApNo() + ": " + ap.getFeeDescription()
                        : "COPY from AP " + ap.getApNo())
                .amount(ap.getAmount())
                .currency(ap.getCurrency())
                .contractPrice(ap.getContractPrice())
                .status("PENDING_ENTRY")
                .isCollectionCopy(true)
                .sourceApId(ap.getId())
                .collectedAmount(BigDecimal.ZERO)
                .build();

        AccountsReceivable saved = receivableRepository.save(ar);
        log.info("Copied AP {} to AR {} (one-key copy, amount={})", ap.getApNo(), arNo, ap.getAmount());
        return saved;
    }

    // ============================================================
    // Settlement
    // ============================================================

    /**
     * Get settlement overview for a business order, showing all AR, AP, and balance.
     */
    @Transactional(readOnly = true)
    public SettlementResponse getBusinessSettlement(String businessNo) {
        List<AccountsReceivable> receivables = receivableRepository.findByBusinessNo(businessNo);
        List<AccountsPayable> payables = payableRepository.findByBusinessNo(businessNo);

        BigDecimal totalReceivable = receivables.stream()
                .map(AccountsReceivable::getAmount)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        BigDecimal totalPayable = payables.stream()
                .map(AccountsPayable::getAmount)
                .reduce(BigDecimal.ZERO, BigDecimal::add);

        BigDecimal balance = totalReceivable.subtract(totalPayable);

        return SettlementResponse.builder()
                .businessNo(businessNo)
                .receivables(receivables)
                .payables(payables)
                .totalReceivable(totalReceivable)
                .totalPayable(totalPayable)
                .balance(balance)
                .receivableCount(receivables.size())
                .payableCount(payables.size())
                .build();
    }

    // ============================================================
    // Price Warnings
    // ============================================================

    /**
     * Find all AR/AP records where the amount differs significantly
     * from the contract or quotation price (difference > 1%).
     */
    @Transactional(readOnly = true)
    public Map<String, List<?>> getPriceWarnings() {
        List<Map<String, Object>> arWarnings = new ArrayList<>();
        List<Map<String, Object>> apWarnings = new ArrayList<>();

        List<AccountsReceivable> allAR = receivableRepository.findAll();
        for (AccountsReceivable ar : allAR) {
            List<String> warnings = checkArPriceDeviation(ar);
            if (!warnings.isEmpty()) {
                Map<String, Object> warningEntry = new LinkedHashMap<>();
                warningEntry.put("id", ar.getId());
                warningEntry.put("arNo", ar.getArNo());
                warningEntry.put("businessNo", ar.getBusinessNo());
                warningEntry.put("amount", ar.getAmount());
                warningEntry.put("contractPrice", ar.getContractPrice());
                warningEntry.put("quotationPrice", ar.getQuotationPrice());
                warningEntry.put("warnings", warnings);
                arWarnings.add(warningEntry);
            }
        }

        List<AccountsPayable> allAP = payableRepository.findAll();
        for (AccountsPayable ap : allAP) {
            List<String> warnings = checkApPriceDeviation(ap);
            if (!warnings.isEmpty()) {
                Map<String, Object> warningEntry = new LinkedHashMap<>();
                warningEntry.put("id", ap.getId());
                warningEntry.put("apNo", ap.getApNo());
                warningEntry.put("businessNo", ap.getBusinessNo());
                warningEntry.put("amount", ap.getAmount());
                warningEntry.put("contractPrice", ap.getContractPrice());
                warningEntry.put("warnings", warnings);
                apWarnings.add(warningEntry);
            }
        }

        Map<String, List<?>> result = new LinkedHashMap<>();
        result.put("arWarnings", arWarnings);
        result.put("apWarnings", apWarnings);
        result.put("totalWarnings", List.of(arWarnings.size() + apWarnings.size()));

        log.info("Price warnings — AR: {}, AP: {}", arWarnings.size(), apWarnings.size());
        return result;
    }

    // ============================================================
    // Foreign Exchange
    // ============================================================

    /**
     * Create a foreign exchange record.
     */
    public ForeignExchange createForeignExchange(ForeignExchange fx) {
        if (fx.getStatus() == null) {
            fx.setStatus("PENDING");
        }
        // Auto-calculate CNY amount if exchange rate and foreign amount are provided
        if (fx.getForeignAmount() != null && fx.getExchangeRate() != null && fx.getCnyAmount() == null) {
            fx.setCnyAmount(fx.getForeignAmount().multiply(fx.getExchangeRate())
                    .setScale(2, RoundingMode.HALF_UP));
        }
        ForeignExchange saved = foreignExchangeRepository.save(fx);
        log.info("Created foreign exchange record for businessNo={}, type={}, amount={} {}",
                fx.getBusinessNo(), fx.getExchangeType(), fx.getForeignAmount(), fx.getForeignCurrency());
        return saved;
    }

    /**
     * List foreign exchange records by business number.
     */
    @Transactional(readOnly = true)
    public List<ForeignExchange> getForeignExchangeByBusinessNo(String businessNo) {
        return foreignExchangeRepository.findByBusinessNo(businessNo);
    }

    // ============================================================
    // Private Helpers
    // ============================================================

    /**
     * Check for price deviations and log warnings.
     */
    private void checkPriceWarning(BigDecimal amount, BigDecimal contractPrice,
                                    BigDecimal quotationPrice, String type, String no) {
        if (amount == null) return;

        if (contractPrice != null && amount.compareTo(contractPrice) < 0) {
            log.warn("Price warning [{} {}]: amount {} < contractPrice {} (difference: {})",
                    type, no, amount, contractPrice,
                    contractPrice.subtract(amount));
        }
        if (quotationPrice != null && amount.compareTo(quotationPrice) < 0) {
            log.warn("Price warning [{} {}]: amount {} < quotationPrice {} (difference: {})",
                    type, no, amount, quotationPrice,
                    quotationPrice.subtract(amount));
        }
    }

    /**
     * Check AR price deviations and return warning messages.
     */
    private List<String> checkArPriceDeviation(AccountsReceivable ar) {
        List<String> warnings = new ArrayList<>();
        if (ar.getAmount() == null) return warnings;

        BigDecimal threshold = ar.getAmount().multiply(new BigDecimal("0.01"));

        if (ar.getContractPrice() != null
                && ar.getAmount().subtract(ar.getContractPrice()).abs().compareTo(threshold) > 0) {
            warnings.add(String.format("Amount %s deviates from contract price %s by %s",
                    ar.getAmount(), ar.getContractPrice(),
                    ar.getAmount().subtract(ar.getContractPrice()).abs()));
        }
        if (ar.getQuotationPrice() != null
                && ar.getAmount().subtract(ar.getQuotationPrice()).abs().compareTo(threshold) > 0) {
            warnings.add(String.format("Amount %s deviates from quotation price %s by %s",
                    ar.getAmount(), ar.getQuotationPrice(),
                    ar.getAmount().subtract(ar.getQuotationPrice()).abs()));
        }
        return warnings;
    }

    /**
     * Check AP price deviations and return warning messages.
     */
    private List<String> checkApPriceDeviation(AccountsPayable ap) {
        List<String> warnings = new ArrayList<>();
        if (ap.getAmount() == null) return warnings;

        BigDecimal threshold = ap.getAmount().multiply(new BigDecimal("0.01"));

        if (ap.getContractPrice() != null
                && ap.getAmount().subtract(ap.getContractPrice()).abs().compareTo(threshold) > 0) {
            warnings.add(String.format("Amount %s deviates from contract price %s by %s",
                    ap.getAmount(), ap.getContractPrice(),
                    ap.getAmount().subtract(ap.getContractPrice()).abs()));
        }
        return warnings;
    }

    /**
     * Validate AR status transitions.
     */
    private void validateArStatusTransition(String currentStatus, String newStatus) {
        Set<String> validTransitions = getValidArTransitions(currentStatus);
        if (!validTransitions.contains(newStatus)) {
            throw new BusinessException(400,
                    String.format("Invalid AR status transition: %s -> %s. Valid transitions: %s",
                            currentStatus, newStatus, validTransitions));
        }
    }

    /**
     * Validate AP status transitions.
     */
    private void validateApStatusTransition(String currentStatus, String newStatus) {
        Set<String> validTransitions = getValidApTransitions(currentStatus);
        if (!validTransitions.contains(newStatus)) {
            throw new BusinessException(400,
                    String.format("Invalid AP status transition: %s -> %s. Valid transitions: %s",
                            currentStatus, newStatus, validTransitions));
        }
    }

    private Set<String> getValidArTransitions(String currentStatus) {
        return switch (currentStatus) {
            case "PENDING_ENTRY" -> Set.of("PENDING_REVIEW", "CANCELLED");
            case "PENDING_REVIEW" -> Set.of("REVIEWED", "PENDING_ENTRY", "CANCELLED");
            case "REVIEWED" -> Set.of("INVOICED", "PENDING_REVIEW", "CANCELLED");
            case "INVOICED" -> Set.of("COLLECTED", "REVIEWED", "CANCELLED");
            case "COLLECTED" -> Set.of("COMPLETED");
            case "COMPLETED" -> Set.of();
            case "CANCELLED" -> Set.of();
            default -> throw new BusinessException(400, "Unknown AR status: " + currentStatus);
        };
    }

    private Set<String> getValidApTransitions(String currentStatus) {
        return switch (currentStatus) {
            case "PENDING_ENTRY" -> Set.of("PENDING_REVIEW", "CANCELLED");
            case "PENDING_REVIEW" -> Set.of("REVIEWED", "PENDING_ENTRY", "CANCELLED");
            case "REVIEWED" -> Set.of("INVOICED", "PENDING_REVIEW", "CANCELLED");
            case "INVOICED" -> Set.of("PAID", "REVIEWED", "CANCELLED");
            case "PAID" -> Set.of("COMPLETED");
            case "COMPLETED" -> Set.of();
            case "CANCELLED" -> Set.of();
            default -> throw new BusinessException(400, "Unknown AP status: " + currentStatus);
        };
    }
}
