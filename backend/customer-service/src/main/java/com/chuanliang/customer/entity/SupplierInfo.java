package com.chuanliang.customer.entity;

import com.chuanliang.common.base.BaseEntity;
import jakarta.persistence.*;
import lombok.*;

@Data
@EqualsAndHashCode(callSuper = true)
@NoArgsConstructor
@AllArgsConstructor
@Builder
@Entity
@Table(name = "supplier_info")
public class SupplierInfo extends BaseEntity {

    @Column(name = "supplier_no", unique = true, nullable = false, length = 64)
    private String supplierNo;

    @Column(name = "supplier_type", length = 64)
    private String supplierType;

    @Column(name = "name_cn", nullable = false, length = 255)
    private String nameCn;

    @Column(name = "name_en", length = 255)
    private String nameEn;

    @Column(name = "credit_code", length = 64)
    private String creditCode;

    @Column(name = "contact_person", length = 128)
    private String contactPerson;

    @Column(name = "contact_phone", length = 32)
    private String contactPhone;

    @Column(name = "contact_email", length = 128)
    private String contactEmail;

    @Column(name = "address", length = 512)
    private String address;

    @Column(name = "service_scope", columnDefinition = "TEXT")
    private String serviceScope;

    @Column(name = "is_active")
    @Builder.Default
    private Boolean isActive = true;
}
