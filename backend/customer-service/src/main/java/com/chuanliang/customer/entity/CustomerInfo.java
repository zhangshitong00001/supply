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
@Table(name = "customer_info")
public class CustomerInfo extends BaseEntity {

    @Column(name = "customer_no", unique = true, nullable = false, length = 64)
    private String customerNo;

    @Column(name = "name_cn", nullable = false, length = 255)
    private String nameCn;

    @Column(name = "name_en", length = 255)
    private String nameEn;

    @Column(name = "credit_code", length = 64)
    private String creditCode;

    @Column(name = "customs_code", length = 64)
    private String customsCode;

    @Column(name = "inspection_code", length = 64)
    private String inspectionCode;

    @Column(name = "contact_person", length = 128)
    private String contactPerson;

    @Column(name = "contact_phone", length = 32)
    private String contactPhone;

    @Column(name = "contact_email", length = 128)
    private String contactEmail;

    @Column(name = "address", length = 512)
    private String address;

    @Column(name = "customer_level", length = 8)
    @Builder.Default
    private String customerLevel = "C";

    @Column(name = "business_scope", columnDefinition = "TEXT")
    private String businessScope;

    @Column(name = "system_access")
    private Boolean systemAccess;

    @Column(name = "is_active")
    @Builder.Default
    private Boolean isActive = true;
}
