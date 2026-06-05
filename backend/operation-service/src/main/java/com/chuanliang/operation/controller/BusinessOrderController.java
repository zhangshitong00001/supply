package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.operation.dto.*;
import com.chuanliang.operation.service.BusinessOrderService;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Pageable;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/v1/business-orders")
@RequiredArgsConstructor
@Slf4j
@Tag(name = "Business Order", description = "Business order management APIs")
public class BusinessOrderController {

    private final BusinessOrderService businessOrderService;

    @PostMapping
    public ApiResponse<BusinessOrderResponse> createOrder(@Valid @RequestBody BusinessOrderCreateRequest request) {
        log.info("REST request to create business order: businessType={}", request.getBusinessType());
        BusinessOrderResponse response = businessOrderService.createOrder(request);
        return ApiResponse.success(response);
    }

    @GetMapping
    public ApiResponse<PageResult<BusinessOrderResponse>> listOrders(
            @RequestParam(required = false) String status,
            @RequestParam(required = false) Long customerId,
            @RequestParam(required = false) Long operatorId,
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) String startDate,
            @RequestParam(required = false) String endDate,
            @RequestParam(required = false) String businessType,
            @RequestParam(defaultValue = "1") int page,
            @RequestParam(defaultValue = "20") int size,
            Pageable pageable) {
        log.info("REST request to list business orders: status={}, customerId={}, page={}, size={}",
                status, customerId, page, size);

        BusinessOrderQueryRequest query = BusinessOrderQueryRequest.builder()
                .status(status)
                .customerId(customerId)
                .operatorId(operatorId)
                .keyword(keyword)
                .businessType(businessType)
                .startDate(startDate != null && !startDate.isEmpty() ? java.time.LocalDate.parse(startDate) : null)
                .endDate(endDate != null && !endDate.isEmpty() ? java.time.LocalDate.parse(endDate) : null)
                .build();

        PageResult<BusinessOrderResponse> result = businessOrderService.listOrders(query, pageable);
        return ApiResponse.success(result);
    }

    @GetMapping("/workbench")
    public ApiResponse<WorkbenchDataResponse> getWorkbenchData() {
        log.info("REST request to get workbench data");
        WorkbenchDataResponse response = businessOrderService.getWorkbenchData();
        return ApiResponse.success(response);
    }

    @GetMapping("/reminders")
    public ApiResponse<?> getReminders(@RequestParam Long operatorId) {
        log.info("REST request to get reminders for operatorId={}", operatorId);
        var reminders = businessOrderService.getReminders(operatorId);
        return ApiResponse.success(reminders);
    }

    @GetMapping("/{businessNo}")
    public ApiResponse<BusinessOrderResponse> getOrder(@PathVariable String businessNo) {
        log.info("REST request to get business order: businessNo={}", businessNo);
        BusinessOrderResponse response = businessOrderService.getOrder(businessNo);
        return ApiResponse.success(response);
    }

    @GetMapping("/{businessNo}/detail")
    public ApiResponse<BusinessOrderDetailResponse> getOrderDetail(@PathVariable String businessNo) {
        log.info("REST request to get business order detail: businessNo={}", businessNo);
        BusinessOrderDetailResponse response = businessOrderService.getOrderDetail(businessNo);
        return ApiResponse.success(response);
    }

    @PutMapping("/{businessNo}/status")
    public ApiResponse<BusinessOrderResponse> updateStatus(
            @PathVariable String businessNo,
            @RequestBody Map<String, String> body) {
        String newStatus = body.get("status");
        log.info("REST request to update business order status: businessNo={}, newStatus={}", businessNo, newStatus);
        BusinessOrderResponse response = businessOrderService.updateOrderStatus(businessNo, newStatus);
        return ApiResponse.success("Status updated successfully", response);
    }

    @GetMapping("/{businessNo}/timeline")
    public ApiResponse<?> getTimeline(@PathVariable String businessNo) {
        log.info("REST request to get business order timeline: businessNo={}", businessNo);
        var timeline = businessOrderService.getTimeline(businessNo);
        return ApiResponse.success(timeline);
    }
}
