package com.chuanliang.finance.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.finance.entity.AccountsPayable;
import com.chuanliang.finance.entity.AccountsReceivable;
import com.chuanliang.finance.repository.AccountsPayableRepository;
import com.chuanliang.finance.repository.AccountsReceivableRepository;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDateTime;
import java.util.*;

@Slf4j
@RestController
@RequestMapping("/api/v1/invoices")
@RequiredArgsConstructor
@Tag(name = "Invoice Management", description = "Invoice generation and batch operations")
public class InvoiceController {

    private final AccountsReceivableRepository receivableRepository;
    private final AccountsPayableRepository payableRepository;

    /**
     * DTO for invoice generation request containing lists of AR and AP IDs.
     */
    public static class GenerateInvoiceRequest {
        public List<Long> arIds;
        public List<Long> apIds;
    }

    /**
     * Response DTO for generated invoices.
     */
    public static class InvoiceEntry {
        public String invoiceNo;
        public String type; // AR or AP
        public Long recordId;
        public String businessNo;
        public String status;
        public LocalDateTime invoicedAt;

        public static InvoiceEntry of(String invoiceNo, String type, Long recordId,
                                       String businessNo, String status, LocalDateTime invoicedAt) {
            InvoiceEntry entry = new InvoiceEntry();
            entry.invoiceNo = invoiceNo;
            entry.type = type;
            entry.recordId = recordId;
            entry.businessNo = businessNo;
            entry.status = status;
            entry.invoicedAt = invoicedAt;
            return entry;
        }
    }

    @PostMapping("/generate")
    @Operation(summary = "Generate invoice batch from selected AR/AP IDs")
    public ApiResponse<List<InvoiceEntry>> generateInvoices(@RequestBody GenerateInvoiceRequest request) {
        log.info("POST /api/v1/invoices/generate — AR ids={}, AP ids={}", request.arIds, request.apIds);
        List<InvoiceEntry> results = new ArrayList<>();
        LocalDateTime now = LocalDateTime.now();

        // Process AR invoice generation
        if (request.arIds != null && !request.arIds.isEmpty()) {
            for (Long arId : request.arIds) {
                AccountsReceivable ar = receivableRepository.findById(arId).orElse(null);
                if (ar != null) {
                    String invoiceNo = generateInvoiceNumber("INV-AR");
                    ar.setInvoiceNo(invoiceNo);
                    ar.setInvoicedAt(now);
                    ar.setStatus("INVOICED");
                    receivableRepository.save(ar);
                    results.add(InvoiceEntry.of(invoiceNo, "AR", ar.getId(),
                            ar.getBusinessNo(), ar.getStatus(), ar.getInvoicedAt()));
                    log.info("Generated AR invoice {} for AR {}", invoiceNo, ar.getArNo());
                }
            }
        }

        // Process AP invoice generation
        if (request.apIds != null && !request.apIds.isEmpty()) {
            for (Long apId : request.apIds) {
                AccountsPayable ap = payableRepository.findById(apId).orElse(null);
                if (ap != null) {
                    String invoiceNo = generateInvoiceNumber("INV-AP");
                    ap.setInvoiceNo(invoiceNo);
                    ap.setInvoicedAt(now);
                    ap.setStatus("INVOICED");
                    payableRepository.save(ap);
                    results.add(InvoiceEntry.of(invoiceNo, "AP", ap.getId(),
                            ap.getBusinessNo(), ap.getStatus(), ap.getInvoicedAt()));
                    log.info("Generated AP invoice {} for AP {}", invoiceNo, ap.getApNo());
                }
            }
        }

        return ApiResponse.success("Generated " + results.size() + " invoices", results);
    }

    @GetMapping
    @Operation(summary = "List all invoiced records")
    public ApiResponse<Map<String, List<?>>> listInvoices() {
        log.info("GET /api/v1/invoices");
        List<AccountsReceivable> invoicedAR = receivableRepository.findAll()
                .stream()
                .filter(ar -> ar.getInvoiceNo() != null)
                .toList();
        List<AccountsPayable> invoicedAP = payableRepository.findAll()
                .stream()
                .filter(ap -> ap.getInvoiceNo() != null)
                .toList();

        Map<String, List<?>> result = new LinkedHashMap<>();
        result.put("receivableInvoices", invoicedAR);
        result.put("payableInvoices", invoicedAP);
        result.put("totalCount", List.of(invoicedAR.size() + invoicedAP.size()));

        return ApiResponse.success(result);
    }

    /**
     * Generate a simple invoice number with timestamp-based uniqueness.
     */
    private String generateInvoiceNumber(String prefix) {
        return prefix + "-" + System.currentTimeMillis();
    }
}
