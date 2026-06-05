package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.operation.entity.DomesticTransport;
import com.chuanliang.operation.entity.InternationalTransport;
import com.chuanliang.operation.service.TransportService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/transport")
@RequiredArgsConstructor
@Slf4j
public class TransportController {

    private final TransportService transportService;

    @PostMapping("/international")
    public ApiResponse<InternationalTransport> createInternationalTransport(@RequestBody InternationalTransport transport) {
        log.info("REST request to create international transport: businessNo={}", transport.getBusinessNo());
        InternationalTransport saved = transportService.createInternationalTransport(transport);
        return ApiResponse.success(saved);
    }

    @GetMapping("/international/{businessNo}")
    public ApiResponse<List<InternationalTransport>> getInternationalByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to get international transports: businessNo={}", businessNo);
        List<InternationalTransport> transports = transportService.getInternationalTransportByBusinessNo(businessNo);
        return ApiResponse.success(transports);
    }

    @PostMapping("/domestic")
    public ApiResponse<DomesticTransport> createDomesticTransport(@RequestBody DomesticTransport transport) {
        log.info("REST request to create domestic transport: businessNo={}", transport.getBusinessNo());
        DomesticTransport saved = transportService.createDomesticTransport(transport);
        return ApiResponse.success(saved);
    }

    @GetMapping("/domestic/{businessNo}")
    public ApiResponse<List<DomesticTransport>> getDomesticByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to get domestic transports: businessNo={}", businessNo);
        List<DomesticTransport> transports = transportService.getDomesticTransportByBusinessNo(businessNo);
        return ApiResponse.success(transports);
    }
}
