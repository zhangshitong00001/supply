package com.chuanliang.operation.entity;

import jakarta.persistence.*;
import lombok.*;

import java.math.BigDecimal;

@Entity
@Table(name = "customs_declaration_item")
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class CustomsDeclarationItem {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private Long declarationId;

    private Integer seqNo;

    @Column(length = 13)
    private String hsCode;

    @Column(length = 500)
    private String productName;

    @Column(length = 500)
    private String productNameEn;

    @Column(length = 500)
    private String specification;

    @Column(precision = 10, scale = 3)
    private BigDecimal quantity;

    @Column(length = 20)
    private String unit;

    @Column(precision = 15, scale = 4)
    private BigDecimal unitPrice;

    @Column(precision = 15, scale = 2)
    private BigDecimal totalPrice;

    @Column(length = 10)
    private String currency;

    @Column(length = 100)
    private String originCountry;

    @Column(length = 100)
    private String destinationCountry;

    @Column(precision = 10, scale = 3)
    private BigDecimal netWeight;

    @Column(precision = 10, scale = 3)
    private BigDecimal grossWeight;
}
