package com.chuanliang.customer.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class SupplierUpdateRequest {

    private String nameCn;
    private String nameEn;
    private String supplierType;
    private String creditCode;
    private String contactPerson;
    private String contactPhone;
    private String contactEmail;
    private String address;
    private String serviceScope;
    private Boolean isActive;
}
