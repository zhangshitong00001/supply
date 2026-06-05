package com.chuanliang.customer.dto;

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
public class CustomerUpdateRequest {

    private String nameCn;
    private String nameEn;
    private String creditCode;
    private String customsCode;
    private String inspectionCode;
    private String contactPerson;
    private String contactPhone;
    private String contactEmail;
    private String address;
    private String customerLevel;
    private String businessScope;
    private Boolean systemAccess;
    private Boolean isActive;

    private String invoiceTitle;
    private String taxNo;
    private String bankName;
    private String bankAccount;
    private LocalDate contractValidity;
    private BigDecimal creditLimit;
    private Boolean releasePermission;
}
