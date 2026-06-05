package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.operation.entity.CertificateRecord;
import com.chuanliang.operation.service.CertificateService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/certificates")
@RequiredArgsConstructor
@Slf4j
public class CertificateController {

    private final CertificateService certificateService;

    @PostMapping
    public ApiResponse<CertificateRecord> create(@RequestBody CertificateRecord record) {
        log.info("REST request to create certificate record: businessNo={}", record.getBusinessNo());
        CertificateRecord saved = certificateService.createCertificate(record);
        return ApiResponse.success(saved);
    }

    @GetMapping("/{businessNo}")
    public ApiResponse<List<CertificateRecord>> getByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to get certificate records: businessNo={}", businessNo);
        List<CertificateRecord> records = certificateService.getCertificatesByBusinessNo(businessNo);
        return ApiResponse.success(records);
    }
}
