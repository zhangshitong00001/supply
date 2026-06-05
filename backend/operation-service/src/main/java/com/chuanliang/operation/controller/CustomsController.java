package com.chuanliang.operation.controller;

import com.chuanliang.common.dto.ApiResponse;
import com.chuanliang.operation.entity.CustomsDeclaration;
import com.chuanliang.operation.service.CustomsService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/customs")
@RequiredArgsConstructor
@Slf4j
public class CustomsController {

    private final CustomsService customsService;

    @PostMapping("/declarations")
    public ApiResponse<CustomsDeclaration> createDeclaration(@RequestBody CustomsDeclaration declaration) {
        log.info("REST request to create customs declaration: businessNo={}", declaration.getBusinessNo());
        CustomsDeclaration saved = customsService.createCustomsDeclaration(declaration);
        return ApiResponse.success(saved);
    }

    @GetMapping("/declarations/{businessNo}")
    public ApiResponse<List<CustomsDeclaration>> getByBusinessNo(@PathVariable String businessNo) {
        log.info("REST request to get customs declarations: businessNo={}", businessNo);
        List<CustomsDeclaration> declarations = customsService.getDeclarationsByBusinessNo(businessNo);
        return ApiResponse.success(declarations);
    }

    @PostMapping("/declarations/{id}/sync")
    public ApiResponse<String> syncToCloud(@PathVariable Long id) {
        log.info("REST request to sync customs declaration to cloud: id={}", id);
        customsService.syncToCloudCustoms(id);
        return ApiResponse.success("Synced declaration " + id + " to cloud customs system");
    }

    @PostMapping("/declarations/{id}/send-tax-confirmation")
    public ApiResponse<String> sendTaxConfirmation(@PathVariable Long id) {
        log.info("REST request to send tax confirmation for declaration: id={}", id);
        customsService.sendTaxConfirmation(id);
        return ApiResponse.success("Tax confirmation sent for declaration " + id);
    }
}
