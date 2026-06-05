package com.chuanliang.customer.dto;

import com.chuanliang.customer.entity.CustomerFinance;
import com.chuanliang.customer.entity.CustomerInfo;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class CustomerResponse {

    private Long id;
    private String customerNo;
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

    // Finance fields
    private String invoiceTitle;
    private String taxNo;
    private String bankName;
    private String bankAccount;
    private LocalDate contractValidity;
    private BigDecimal creditLimit;
    private Boolean releasePermission;

    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;

    public static CustomerResponse from(CustomerInfo info, CustomerFinance finance) {
        CustomerResponseBuilder builder = CustomerResponse.builder()
                .id(info.getId())
                .customerNo(info.getCustomerNo())
                .nameCn(info.getNameCn())
                .nameEn(info.getNameEn())
                .creditCode(info.getCreditCode())
                .customsCode(info.getCustomsCode())
                .inspectionCode(info.getInspectionCode())
                .contactPerson(info.getContactPerson())
                .contactPhone(info.getContactPhone())
                .contactEmail(info.getContactEmail())
                .address(info.getAddress())
                .customerLevel(info.getCustomerLevel())
                .businessScope(info.getBusinessScope())
                .systemAccess(info.getSystemAccess())
                .isActive(info.getIsActive())
                .createdAt(info.getCreatedAt())
                .updatedAt(info.getUpdatedAt());

        if (finance != null) {
            builder.invoiceTitle(finance.getInvoiceTitle())
                    .taxNo(finance.getTaxNo())
                    .bankName(finance.getBankName())
                    .bankAccount(finance.getBankAccount())
                    .contractValidity(finance.getContractValidity())
                    .creditLimit(finance.getCreditLimit())
                    .releasePermission(finance.getReleasePermission());
        }

        return builder.build();
    }
}
