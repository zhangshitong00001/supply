package com.chuanliang.operation.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class BusinessOrderCreateRequest {

    @NotNull(message = "Customer ID is required")
    private Long customerId;

    private Long contractId;

    @NotBlank(message = "Business type is required")
    private String businessType;

    private String productName;
    private String productNameEn;
    private String hsCode;

    private Integer quantity;
    private String unit;

    private BigDecimal grossWeight;
    private BigDecimal netWeight;
    private BigDecimal volume;

    private Integer packageCount;
    private String packageType;
    private String containerType;
    private String containerNo;

    private String originCountry;
    private String destinationCountry;
    private String portOfLoading;
    private String portOfDischarge;

    private String inquiryIds;
    private Long quotationId;

    private Boolean isAgentPurchase;
    private Boolean needForeignExchange;
    private Boolean needSalesInvoice;

    private Long operatorId;

    private String remark;
}
