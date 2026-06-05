package com.chuanliang.customer.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.common.dto.PageResult;
import com.chuanliang.customer.entity.CustomsInfo;
import com.chuanliang.customer.service.CustomsInfoService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.data.domain.Sort;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Slf4j
@RestController
@RequestMapping("/api/v1/customs-info")
@RequiredArgsConstructor
public class CustomsInfoController {

    private final CustomsInfoService customsInfoService;

    @GetMapping
    public ApiResponse<PageResult<CustomsInfo>> search(
            @RequestParam(required = false, defaultValue = "") String keyword,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "20") int size) {
        log.info("GET /api/v1/customs-info - Searching: keyword={}, page={}, size={}", keyword, page, size);
        Pageable pageable = PageRequest.of(page, size, Sort.by(Sort.Direction.ASC, "hsCode"));
        Page<CustomsInfo> result = customsInfoService.searchCustomsInfo(keyword, pageable);
        return ApiResponse.success(PageResult.from(result));
    }

    @GetMapping("/{hsCode}")
    public ApiResponse<CustomsInfo> getByHsCode(@PathVariable String hsCode) {
        log.info("GET /api/v1/customs-info/{} - Fetching by HS code", hsCode);
        CustomsInfo info = customsInfoService.getByHsCode(hsCode);
        return ApiResponse.success(info);
    }

    @GetMapping("/query")
    public ApiResponse<List<CustomsInfo>> query(
            @RequestParam String originCountry,
            @RequestParam String hsCode) {
        log.info("GET /api/v1/customs-info/query - Querying: originCountry={}, hsCode={}", originCountry, hsCode);
        List<CustomsInfo> results = customsInfoService.queryByCountryAndHs(originCountry, hsCode);
        return ApiResponse.success(results);
    }
}
