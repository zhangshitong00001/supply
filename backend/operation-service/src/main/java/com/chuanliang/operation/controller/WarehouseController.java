package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.operation.entity.WarehouseRecord;
import com.chuanliang.operation.service.WarehouseService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/warehouse")
@RequiredArgsConstructor
@Slf4j
public class WarehouseController {

    private final WarehouseService warehouseService;

    @PostMapping("/records")
    public ApiResponse<WarehouseRecord> createRecord(@RequestBody WarehouseRecord record) {
        log.info("REST request to create warehouse record: businessNo={}", record.getBusinessNo());
        WarehouseRecord saved = warehouseService.createWarehouseRecord(record);
        return ApiResponse.success(saved);
    }

    @GetMapping("/records/{businessNo}")
    public ApiResponse<List<WarehouseRecord>> getByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to get warehouse records: businessNo={}", businessNo);
        List<WarehouseRecord> records = warehouseService.getRecordsByBusinessNo(businessNo);
        return ApiResponse.success(records);
    }
}
