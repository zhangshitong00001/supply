package com.chuanliang.operation.dto;

import com.chuanliang.operation.entity.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class BusinessOrderDetailResponse {

    private BusinessOrderResponse orderInfo;
    private List<BusinessTimeline> timeline;
    private List<InternationalTransport> internationalTransports;
    private List<DomesticTransport> domesticTransports;
    private List<CustomsDeclaration> customsDeclarations;
    private List<WarehouseRecord> warehouseRecords;
    private List<CertificateRecord> certificateRecords;
    private List<Attachment> attachments;
}
