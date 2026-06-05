package com.chuanliang.inquiry.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.inquiry.entity.SalesContract;
import com.chuanliang.inquiry.service.ContractService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.web.bind.annotation.*;

@Slf4j
@RestController
@RequestMapping("/api/v1/contracts")
@RequiredArgsConstructor
@Tag(name = "Contract Management", description = "Sales contract operations")
public class ContractController {

    private final ContractService contractService;

    @PostMapping
    @Operation(summary = "Create a new sales contract")
    public ApiResponse<SalesContract> create(@RequestBody SalesContract request) {
        log.info("POST /api/v1/contracts — creating contract for customerId={}", request.getCustomerId());
        SalesContract result = contractService.createContract(request);
        return ApiResponse.success(result);
    }

    @GetMapping
    @Operation(summary = "List sales contracts")
    public ApiResponse<PageResult<SalesContract>> list(
            @RequestParam(required = false) Long customerId,
            @RequestParam(required = false) String status,
            Pageable pageable) {
        log.info("GET /api/v1/contracts — customerId={}, status={}", customerId, status);
        Page<SalesContract> page = contractService.listContracts(customerId, status, pageable);
        return ApiResponse.success(PageResult.of(page));
    }

    @GetMapping("/{contractNo}")
    @Operation(summary = "Get contract detail")
    public ApiResponse<SalesContract> getDetail(@PathVariable String contractNo) {
        log.info("GET /api/v1/contracts/{}", contractNo);
        SalesContract contract = contractService.getByContractNo(contractNo);
        return ApiResponse.success(contract);
    }

    @PutMapping("/{contractNo}/status")
    @Operation(summary = "Update contract status")
    public ApiResponse<SalesContract> updateStatus(
            @PathVariable String contractNo,
            @RequestBody SalesContract statusUpdate) {
        log.info("PUT /api/v1/contracts/{}/status — new status: {}", contractNo, statusUpdate.getStatus());
        SalesContract contract = contractService.getByContractNo(contractNo);
        SalesContract updated = contractService.updateStatus(contract.getId(), statusUpdate.getStatus());
        return ApiResponse.success(updated);
    }
}
