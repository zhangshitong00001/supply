package com.chuanliang.inquiry.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.inquiry.entity.Quotation;
import com.chuanliang.inquiry.entity.SalesContract;
import com.chuanliang.inquiry.service.QuotationService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Slf4j
@RestController
@RequestMapping("/api/v1/quotations")
@RequiredArgsConstructor
@Tag(name = "Quotation Management", description = "Quotation and pricing operations")
public class QuotationController {

    private final QuotationService quotationService;

    @PostMapping
    @Operation(summary = "Create a new quotation")
    public ApiResponse<Quotation> create(@RequestBody Quotation request) {
        log.info("POST /api/v1/quotations — creating quotation for customerId={}", request.getCustomerId());
        Quotation result = quotationService.createQuotation(request);
        return ApiResponse.success(result);
    }

    @GetMapping
    @Operation(summary = "List quotations")
    public ApiResponse<PageResult<Quotation>> list(
            @RequestParam(required = false) Long customerId,
            @RequestParam(required = false) String status,
            Pageable pageable) {
        log.info("GET /api/v1/quotations — customerId={}, status={}", customerId, status);
        Page<Quotation> page = quotationService.listQuotations(customerId, status, pageable);
        return ApiResponse.success(PageResult.of(page));
    }

    @GetMapping("/{quotationNo}")
    @Operation(summary = "Get quotation detail")
    public ApiResponse<Quotation> getDetail(@PathVariable String quotationNo) {
        log.info("GET /api/v1/quotations/{}", quotationNo);
        Quotation quotation = quotationService.getByQuotationNo(quotationNo);
        return ApiResponse.success(quotation);
    }

    @GetMapping("/{quotationNo}/history")
    @Operation(summary = "Get history prices for the same customer and HS code")
    public ApiResponse<List<Quotation>> getHistory(
            @PathVariable String quotationNo,
            @RequestParam(required = false) String hsCode) {
        log.info("GET /api/v1/quotations/{}/history — hsCode={}", quotationNo, hsCode);
        Quotation quotation = quotationService.getByQuotationNo(quotationNo);
        List<Quotation> history = quotationService.getHistoryPrices(quotation.getCustomerId(), hsCode);
        return ApiResponse.success(history);
    }

    @PostMapping("/{quotationNo}/send-to-customer")
    @Operation(summary = "Send quotation to customer (stub)")
    public ApiResponse<String> sendToCustomer(@PathVariable String quotationNo) {
        log.info("POST /api/v1/quotations/{}/send-to-customer", quotationNo);
        Quotation quotation = quotationService.getByQuotationNo(quotationNo);
        quotationService.sendToCustomer(quotation.getId());
        return ApiResponse.success("Quotation sent to customer (stub)");
    }

    @PostMapping("/{quotationNo}/convert-to-contract")
    @Operation(summary = "Convert quotation to sales contract")
    public ApiResponse<SalesContract> convertToContract(@PathVariable String quotationNo) {
        log.info("POST /api/v1/quotations/{}/convert-to-contract", quotationNo);
        Quotation quotation = quotationService.getByQuotationNo(quotationNo);
        SalesContract contract = quotationService.convertToContract(quotation.getId());
        return ApiResponse.success(contract);
    }
}
