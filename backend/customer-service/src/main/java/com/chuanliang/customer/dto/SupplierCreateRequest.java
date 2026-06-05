package com.chuanliang.customer.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class SupplierCreateRequest {

    @NotBlank(message = "Supplier name (CN) is required")
    @Size(max = 255, message = "Supplier name (CN) must be at most 255 characters")
    private String nameCn;

    @Size(max = 255, message = "Supplier name (EN) must be at most 255 characters")
    private String nameEn;

    @Size(max = 64, message = "Supplier type must be at most 64 characters")
    private String supplierType;

    @Size(max = 64, message = "Credit code must be at most 64 characters")
    private String creditCode;

    private String contactPerson;
    private String contactPhone;
    private String contactEmail;
    private String address;
    private String serviceScope;
    private Boolean isActive;
}
