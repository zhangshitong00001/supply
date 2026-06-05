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
@Table(name = "customer_special_requirements")
public class CustomerSpecialRequirement extends BaseEntity {

    @Column(name = "customer_id", nullable = false)
    private Long customerId;

    @Column(name = "requirement_type", length = 64)
    private String requirementType;

    @Column(name = "product_keywords", columnDefinition = "TEXT")
    private String productKeywords;

    @Column(name = "content", columnDefinition = "TEXT")
    private String content;
}
