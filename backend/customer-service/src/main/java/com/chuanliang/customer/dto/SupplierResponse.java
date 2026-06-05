package com.chuanliang.customer.dto;

import com.chuanliang.customer.entity.SupplierInfo;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class SupplierResponse {

    private Long id;
    private String supplierNo;
    private String supplierType;
    private String nameCn;
    private String nameEn;
    private String creditCode;
    private String contactPerson;
    private String contactPhone;
    private String contactEmail;
    private String address;
    private String serviceScope;
    private Boolean isActive;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;

    public static SupplierResponse from(SupplierInfo info) {
        return SupplierResponse.builder()
                .id(info.getId())
                .supplierNo(info.getSupplierNo())
                .supplierType(info.getSupplierType())
                .nameCn(info.getNameCn())
                .nameEn(info.getNameEn())
                .creditCode(info.getCreditCode())
                .contactPerson(info.getContactPerson())
                .contactPhone(info.getContactPhone())
                .contactEmail(info.getContactEmail())
                .address(info.getAddress())
                .serviceScope(info.getServiceScope())
                .isActive(info.getIsActive())
                .createdAt(info.getCreatedAt())
                .updatedAt(info.getUpdatedAt())
                .build();
    }
}
