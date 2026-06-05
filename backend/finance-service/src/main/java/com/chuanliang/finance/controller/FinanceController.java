package com.chuanliang.finance.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.finance.entity.AccountsPayable;
import com.chuanliang.finance.entity.AccountsReceivable;
import com.chuanliang.finance.entity.ForeignExchange;
import com.chuanliang.finance.service.FinanceService;
import com.chuanliang.finance.service.SettlementResponse;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/finance")
@RequiredArgsConstructor
@Tag(name = "Finance Management", description = "AR, AP, settlement, exchange, and invoice operations")
public class FinanceController {

    private final FinanceService financeService;

    // ============================================================
    // Accounts Receivable
    // ============================================================

    @GetMapping("/accounts-receivable")
    @Operation(summary = "List accounts receivable")
    public ApiResponse<PageResult<AccountsReceivable>> listReceivables(
            @RequestParam(required = false) String status,
            @RequestParam(required = false) Long customerId,
            @RequestParam(required = false) String businessNo,
            Pageable pageable) {
        log.info("GET /api/v1/finance/accounts-receivable — status={}, customerId={}, businessNo={}",
                status, customerId, businessNo);
        Page<AccountsReceivable> page = financeService.listReceivables(status, customerId, businessNo, pageable);
        return ApiResponse.success(PageResult.of(page));
    }

    @PostMapping("/accounts-receivable")
    @Operation(summary = "Create accounts receivable")
    public ApiResponse<AccountsReceivable> createReceivable(@RequestBody AccountsReceivable request) {
        log.info("POST /api/v1/finance/accounts-receivable — businessNo={}, amount={}", request.getBusinessNo(), request.getAmount());
        AccountsReceivable result = financeService.createReceivable(request);
        return ApiResponse.success(result);
    }

    @PutMapping("/accounts-receivable/{id}/status")
    @Operation(summary = "Update accounts receivable status")
    public ApiResponse<AccountsReceivable> updateReceivableStatus(
            @PathVariable Long id,
            @RequestBody AccountsReceivable statusUpdate) {
        log.info("PUT /api/v1/finance/accounts-receivable/{}/status — new status: {}", id, statusUpdate.getStatus());
        AccountsReceivable result = financeService.updateReceivableStatus(id, statusUpdate.getStatus());
        return ApiResponse.success(result);
    }

    // ============================================================
    // Accounts Payable
    // ============================================================

    @GetMapping("/accounts-payable")
    @Operation(summary = "List accounts payable")
    public ApiResponse<PageResult<AccountsPayable>> listPayables(
            @RequestParam(required = false) String status,
            @RequestParam(required = false) Long supplierId,
            @RequestParam(required = false) String businessNo,
            Pageable pageable) {
        log.info("GET /api/v1/finance/accounts-payable — status={}, supplierId={}, businessNo={}",
                status, supplierId, businessNo);
        Page<AccountsPayable> page = financeService.listPayables(status, supplierId, businessNo, pageable);
        return ApiResponse.success(PageResult.of(page));
    }

    @PostMapping("/accounts-payable")
    @Operation(summary = "Create accounts payable")
    public ApiResponse<AccountsPayable> createPayable(@RequestBody AccountsPayable request) {
        log.info("POST /api/v1/finance/accounts-payable — businessNo={}, amount={}", request.getBusinessNo(), request.getAmount());
        AccountsPayable result = financeService.createPayable(request);
        return ApiResponse.success(result);
    }

    @PutMapping("/accounts-payable/{id}/status")
    @Operation(summary = "Update accounts payable status")
    public ApiResponse<AccountsPayable> updatePayableStatus(
            @PathVariable Long id,
            @RequestBody AccountsPayable statusUpdate) {
        log.info("PUT /api/v1/finance/accounts-payable/{}/status — new status: {}", id, statusUpdate.getStatus());
        AccountsPayable result = financeService.updatePayableStatus(id, statusUpdate.getStatus());
        return ApiResponse.success(result);
    }

    @PostMapping("/accounts-payable/{id}/copy-to-receivable")
    @Operation(summary = "One-key copy: create AR from AP (copies AP to customer AR)")
    public ApiResponse<AccountsReceivable> copyPayableToReceivable(@PathVariable Long id) {
        log.info("POST /api/v1/finance/accounts-payable/{}/copy-to-receivable", id);
        AccountsReceivable result = financeService.copyPayableToReceivable(id);
        return ApiResponse.success(result);
    }

    // ============================================================
    // Settlement
    // ============================================================

    @GetMapping("/settlement/{businessNo}")
    @Operation(summary = "Get settlement overview for a business order")
    public ApiResponse<SettlementResponse> getSettlement(@PathVariable String businessNo) {
        log.info("GET /api/v1/finance/settlement/{}", businessNo);
        SettlementResponse settlement = financeService.getBusinessSettlement(businessNo);
        return ApiResponse.success(settlement);
    }

    // ============================================================
    // Price Warnings
    // ============================================================

    @GetMapping("/price-warnings")
    @Operation(summary = "Get all price warnings (amount vs contract/quotation deviations)")
    public ApiResponse<Map<String, List<?>>> getPriceWarnings() {
        log.info("GET /api/v1/finance/price-warnings");
        Map<String, List<?>> warnings = financeService.getPriceWarnings();
        return ApiResponse.success(warnings);
    }

    // ============================================================
    // Foreign Exchange
    // ============================================================

    @PostMapping("/foreign-exchange")
    @Operation(summary = "Create foreign exchange record")
    public ApiResponse<ForeignExchange> createForeignExchange(@RequestBody ForeignExchange request) {
        log.info("POST /api/v1/finance/foreign-exchange — businessNo={}, exchangeType={}", request.getBusinessNo(), request.getExchangeType());
        ForeignExchange result = financeService.createForeignExchange(request);
        return ApiResponse.success(result);
    }

    @GetMapping("/foreign-exchange/{businessNo}")
    @Operation(summary = "List foreign exchange records by business number")
    public ApiResponse<List<ForeignExchange>> listForeignExchange(@PathVariable String businessNo) {
        log.info("GET /api/v1/finance/foreign-exchange/{}", businessNo);
        List<ForeignExchange> list = financeService.getForeignExchangeByBusinessNo(businessNo);
        return ApiResponse.success(list);
    }
}
