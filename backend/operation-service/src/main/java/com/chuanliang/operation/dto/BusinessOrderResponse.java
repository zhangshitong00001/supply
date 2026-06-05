package com.chuanliang.operation.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class BusinessOrderResponse {

    private Long id;
    private String businessNo;
    private Long contractId;
    private Long customerId;
    private String inquiryIds;
    private Long quotationId;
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
    private Boolean isAgentPurchase;
    private Boolean needForeignExchange;
    private Boolean needSalesInvoice;
    private String status;
    private String currentNode;
    private Long operatorId;
    private LocalDateTime completedAt;
    private Boolean isArchived;
    private String remark;
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
}
