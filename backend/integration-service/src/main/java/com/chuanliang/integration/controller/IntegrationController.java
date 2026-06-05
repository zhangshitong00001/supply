package com.chuanliang.integration.controller;

import com.chuanliang.common.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/integration")
@RequiredArgsConstructor
public class IntegrationController {

    @PostMapping("/customs/push-declaration")
    public ApiResponse<Map<String, Object>> pushToCloud(@RequestBody Map<String, Object> body) {
        log.info("POST /api/v1/integration/customs/push-declaration - Pushing to cloud customs: {}", body);
        return ApiResponse.success(Map.of(
                "syncStatus", "PENDING",
                "message", "云报关推送已提交"
        ));
    }

    @PostMapping("/customs/callback")
    public ApiResponse<Map<String, String>> customsCallback(@RequestBody Map<String, Object> body) {
        log.info("POST /api/v1/integration/customs/callback - Customs callback received: {}", body);
        return ApiResponse.success(Map.of(
                "status", "received",
                "message", "海关回调数据已接收"
        ));
    }

    @PostMapping("/kingdee/push-voucher")
    public ApiResponse<Map<String, Object>> pushToKingdee(@RequestBody Map<String, Object> body) {
        log.info("POST /api/v1/integration/kingdee/push-voucher - Pushing to Kingdee: {}", body);
        return ApiResponse.success(Map.of(
                "syncStatus", "PENDING",
                "message", "金蝶凭证推送已提交"
        ));
    }

    @PostMapping("/ai/freight-collect")
    public ApiResponse<Map<String, Object>> triggerFreightCollect(
            @RequestBody(required = false) Map<String, Object> params) {
        log.info("POST /api/v1/integration/ai/freight-collect - Triggering freight collection: {}", params);
        return ApiResponse.success(Map.of(
                "status", "PENDING",
                "message", "运费采集任务已触发"
        ));
    }

    @PostMapping("/ai/schedule-update")
    public ApiResponse<Map<String, String>> triggerScheduleUpdate() {
        log.info("POST /api/v1/integration/ai/schedule-update - Triggering schedule update");
        return ApiResponse.success(Map.of(
                "status", "PENDING",
                "message", "船期更新任务已触发"
        ));
    }

    @GetMapping("/ai/exchange-rate")
    public ApiResponse<Map<String, Object>> getExchangeRate(
            @RequestParam(required = false, defaultValue = "USD/CNY") String currencyPair) {
        log.info("GET /api/v1/integration/ai/exchange-rate - currencyPair={}", currencyPair);
        return ApiResponse.success(Map.of(
                "rate", 7.2456,
                "currencyPair", currencyPair,
                "updateTime", "2024-06-04T10:00:00"
        ));
    }
}
