package com.chuanliang.inquiry.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.inquiry.entity.InquiryDetail;
import com.chuanliang.inquiry.entity.InquiryOrder;
import com.chuanliang.inquiry.entity.Quotation;
import com.chuanliang.inquiry.service.InquiryService;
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
@RequestMapping("/api/v1/inquiries")
@RequiredArgsConstructor
@Tag(name = "Inquiry Management", description = "Customer inquiry order operations")
public class InquiryController {

    private final InquiryService inquiryService;

    @PostMapping
    @Operation(summary = "Create a new inquiry order")
    public ApiResponse<InquiryOrder> create(@RequestBody InquiryOrder request) {
        log.info("POST /api/v1/inquiries — creating inquiry for customerId={}", request.getCustomerId());
        InquiryOrder result = inquiryService.createInquiry(request);
        return ApiResponse.success(result);
    }

    @GetMapping
    @Operation(summary = "List inquiry orders")
    public ApiResponse<PageResult<InquiryOrder>> list(
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) String status,
            @RequestParam(required = false) Long customerId,
            Pageable pageable) {
        log.info("GET /api/v1/inquiries — status={}, customerId={}", status, customerId);
        Page<InquiryOrder> page = inquiryService.listInquiries(keyword, status, customerId, pageable);
        return ApiResponse.success(PageResult.of(page));
    }

    @GetMapping("/{inquiryNo}")
    @Operation(summary = "Get inquiry order detail")
    public ApiResponse<InquiryOrder> getDetail(@PathVariable String inquiryNo) {
        log.info("GET /api/v1/inquiries/{}", inquiryNo);
        InquiryOrder inquiry = inquiryService.getByInquiryNo(inquiryNo);
        return ApiResponse.success(inquiry);
    }

    @PostMapping("/{inquiryNo}/reply")
    @Operation(summary = "Reply to an inquiry with a detail segment")
    public ApiResponse<InquiryDetail> reply(
            @PathVariable String inquiryNo,
            @RequestBody InquiryDetail detail) {
        log.info("POST /api/v1/inquiries/{}/reply", inquiryNo);
        InquiryOrder inquiry = inquiryService.getByInquiryNo(inquiryNo);
        InquiryDetail result = inquiryService.replyInquiry(inquiry.getId(), detail);
        return ApiResponse.success(result);
    }

    @PostMapping("/{inquiryNo}/notify-suppliers")
    @Operation(summary = "Notify suppliers via SMS (stub)")
    public ApiResponse<String> notifySuppliers(@PathVariable String inquiryNo) {
        log.info("POST /api/v1/inquiries/{}/notify-suppliers", inquiryNo);
        InquiryOrder inquiry = inquiryService.getByInquiryNo(inquiryNo);
        inquiryService.notifySuppliers(inquiry.getId());
        return ApiResponse.success("Suppliers notified (stub)");
    }

    @PostMapping("/{inquiryNo}/convert-to-quotation")
    @Operation(summary = "Convert inquiry to quotation")
    public ApiResponse<Quotation> convertToQuotation(@PathVariable String inquiryNo) {
        log.info("POST /api/v1/inquiries/{}/convert-to-quotation", inquiryNo);
        InquiryOrder inquiry = inquiryService.getByInquiryNo(inquiryNo);
        Quotation quotation = inquiryService.convertToQuotation(inquiry.getId());
        return ApiResponse.success(quotation);
    }
}
