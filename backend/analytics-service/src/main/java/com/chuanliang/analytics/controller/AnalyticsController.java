package com.chuanliang.analytics.controller;

import com.chuanliang.common.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Pageable;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/analytics")
@RequiredArgsConstructor
public class AnalyticsController {

    @GetMapping("/full-query")
    public ApiResponse<Map<String, Object>> fullQuery(
            @RequestParam String keyword,
            Pageable pageable) {
        log.info("GET /api/v1/analytics/full-query - keyword={}, pageable={}", keyword, pageable);
        return ApiResponse.success(Map.of(
                "message", "ES搜索功能开发中",
                "data", List.of()
        ));
    }

    @GetMapping("/dashboard-stats")
    public ApiResponse<Map<String, Object>> dashboardStats(
            @RequestParam(required = false) String period) {
        log.info("GET /api/v1/analytics/dashboard-stats - period={}", period);
        return ApiResponse.success(Map.of(
                "monthlyBusinessCount", List.of(45, 52, 38, 61, 55, 48, 67, 59, 72, 65, 58, 70),
                "revenueByMonth", List.of(120000, 135000, 98000, 155000, 142000, 125000, 168000, 150000, 180000, 165000, 148000, 175000),
                "transportTypeDistribution", List.of(
                        Map.of("type", "海运", "count", 145),
                        Map.of("type", "空运", "count", 89),
                        Map.of("type", "陆运", "count", 67),
                        Map.of("type", "铁路", "count", 34)
                ),
                "topCustomers", List.of(
                        Map.of("name", "客户A", "count", 28, "revenue", 450000),
                        Map.of("name", "客户B", "count", 22, "revenue", 380000),
                        Map.of("name", "客户C", "count", 18, "revenue", 310000),
                        Map.of("name", "客户D", "count", 15, "revenue", 260000),
                        Map.of("name", "客户E", "count", 12, "revenue", 210000)
                )
        ));
    }

    @GetMapping("/profit-report")
    public ApiResponse<Map<String, Object>> profitReport(
            @RequestParam String startDate,
            @RequestParam String endDate) {
        log.info("GET /api/v1/analytics/profit-report - startDate={}, endDate={}", startDate, endDate);
        return ApiResponse.success(Map.of(
                "period", Map.of("startDate", startDate, "endDate", endDate),
                "totalRevenue", 1250000.00,
                "totalCost", 980000.00,
                "grossProfit", 270000.00,
                "profitMargin", 0.216,
                "details", List.of()
        ));
    }

    @GetMapping("/kpi-report")
    public ApiResponse<Map<String, Object>> kpiReport(
            @RequestParam String period) {
        log.info("GET /api/v1/analytics/kpi-report - period={}", period);
        return ApiResponse.success(Map.of(
                "period", period,
                "onTimeDeliveryRate", 0.95,
                "customerSatisfaction", 4.6,
                "orderAccuracy", 0.98,
                "costControlRate", 0.88,
                "abnormalResolutionRate", 0.92
        ));
    }

    @GetMapping("/abnormal-report")
    public ApiResponse<Map<String, Object>> abnormalReport(
            @RequestParam String startDate,
            @RequestParam String endDate) {
        log.info("GET /api/v1/analytics/abnormal-report - startDate={}, endDate={}", startDate, endDate);
        return ApiResponse.success(Map.of(
                "period", Map.of("startDate", startDate, "endDate", endDate),
                "totalAbnormal", 23,
                "resolved", 18,
                "unresolved", 5,
                "resolutionRate", 0.783,
                "abnormalByType", List.of(
                        Map.of("type", "清关延误", "count", 8),
                        Map.of("type", "运输延误", "count", 6),
                        Map.of("type", "单据异常", "count", 5),
                        Map.of("type", "费用异常", "count", 4)
                )
        ));
    }

    @GetMapping("/workload-report")
    public ApiResponse<List<Map<String, Object>>> workloadReport(
            @RequestParam String period) {
        log.info("GET /api/v1/analytics/workload-report - period={}", period);
        return ApiResponse.success(List.of(
                Map.of("operatorName", "张三", "totalCount", 56, "completedCount", 52,
                        "abnormalCount", 4, "onTimeRate", 0.93),
                Map.of("operatorName", "李四", "totalCount", 48, "completedCount", 45,
                        "abnormalCount", 3, "onTimeRate", 0.94),
                Map.of("operatorName", "王五", "totalCount", 62, "completedCount", 58,
                        "abnormalCount", 4, "onTimeRate", 0.91),
                Map.of("operatorName", "赵六", "totalCount", 41, "completedCount", 39,
                        "abnormalCount", 2, "onTimeRate", 0.95)
        ));
    }
}
