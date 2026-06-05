package com.chuanliang.customer.dto;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDate;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class CustomerCreateRequest {

    @NotBlank(message = "Customer name (CN) is required")
    @Size(max = 255, message = "Customer name (CN) must be at most 255 characters")
    private String nameCn;

    @Size(max = 255, message = "Customer name (EN) must be at most 255 characters")
    private String nameEn;

    @Size(max = 64, message = "Credit code must be at most 64 characters")
    private String creditCode;

    @Size(max = 64, message = "Customs code must be at most 64 characters")
    private String customsCode;

    @Size(max = 64, message = "Inspection code must be at most 64 characters")
    private String inspectionCode;

    private String contactPerson;
    private String contactPhone;
    private String contactEmail;
    private String address;
    private String customerLevel;
    private String businessScope;
    private Boolean systemAccess;
    private Boolean isActive;

    @Valid
    private CustomerFinanceDto finance;

    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
    public static class CustomerFinanceDto {
        private String invoiceTitle;
        private String taxNo;
        private String bankName;
        private String bankAccount;
        private LocalDate contractValidity;
        private BigDecimal creditLimit;
        private Boolean releasePermission;
    }
}
