package com.chuanliang.customer.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.customer.dto.SupplierCreateRequest;
import com.chuanliang.customer.dto.SupplierResponse;
import com.chuanliang.customer.dto.SupplierUpdateRequest;
import com.chuanliang.customer.service.SupplierService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.Collections;
import java.util.List;
import java.util.Map;

@Slf4j
@RestController
@RequestMapping("/api/v1/suppliers")
@RequiredArgsConstructor
public class SupplierController {

    private final SupplierService supplierService;

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ApiResponse<SupplierResponse> createSupplier(@Valid @RequestBody SupplierCreateRequest request) {
        log.info("POST /api/v1/suppliers - Creating supplier");
        SupplierResponse response = supplierService.createSupplier(request);
        return ApiResponse.success(response);
    }

    @GetMapping
    public ApiResponse<PageResult<SupplierResponse>> listSuppliers(
            @RequestParam(required = false) String keyword,
            @RequestParam(required = false) String supplierType,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        log.info("GET /api/v1/suppliers - Listing suppliers: keyword={}, type={}, page={}, size={}",
                keyword, supplierType, page, size);
        Pageable pageable = PageRequest.of(page, size, Sort.by(Sort.Direction.DESC, "createdAt"));
        Page<SupplierResponse> result = supplierService.listSuppliers(keyword, supplierType, pageable);
        return ApiResponse.success(PageResult.from(result));
    }

    @GetMapping("/{supplierNo}")
    public ApiResponse<SupplierResponse> getSupplier(@PathVariable String supplierNo) {
        log.info("GET /api/v1/suppliers/{} - Fetching supplier", supplierNo);
        SupplierResponse response = supplierService.getSupplierByNo(supplierNo);
        return ApiResponse.success(response);
    }

    @PutMapping("/{id}")
    public ApiResponse<SupplierResponse> updateSupplier(
            @PathVariable Long id,
            @RequestBody SupplierUpdateRequest request) {
        log.info("PUT /api/v1/suppliers/{} - Updating supplier", id);
        SupplierResponse response = supplierService.updateSupplier(id, request);
        return ApiResponse.success(response);
    }

    @DeleteMapping("/{id}")
    public ApiResponse<Void> deleteSupplier(@PathVariable Long id) {
        log.info("DELETE /api/v1/suppliers/{} - Deleting supplier", id);
        supplierService.deleteSupplier(id);
        return ApiResponse.success(null);
    }

    @GetMapping("/{supplierNo}/prices")
    public ApiResponse<List<Map<String, Object>>> getSupplierPrices(@PathVariable String supplierNo) {
        log.info("GET /api/v1/suppliers/{}/prices - Fetching prices (stub)", supplierNo);
        // Stub: return empty list for now
        return ApiResponse.success(Collections.emptyList());
    }
}
