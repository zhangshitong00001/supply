package com.chuanliang.operation.service;

import com.chuanliang.operation.entity.DomesticTransport;
import com.chuanliang.operation.entity.InternationalTransport;
import com.chuanliang.operation.repository.DomesticTransportRepository;
import com.chuanliang.operation.repository.InternationalTransportRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class TransportService {

    private final InternationalTransportRepository internationalTransportRepository;
    private final DomesticTransportRepository domesticTransportRepository;

    // --- International Transport ---

    public InternationalTransport createInternationalTransport(InternationalTransport transport) {
        log.info("Creating international transport for businessNo={}", transport.getBusinessNo());
        return internationalTransportRepository.save(transport);
    }

    public InternationalTransport updateInternationalTransport(Long id, InternationalTransport transport) {
        InternationalTransport existing = internationalTransportRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("International transport not found: " + id));
        // Update fields from transport to existing (simplified - map fields as needed)
        existing.setTransportNo(transport.getTransportNo());
        existing.setCarrier(transport.getCarrier());
        existing.setVesselName(transport.getVesselName());
        existing.setVoyageNo(transport.getVoyageNo());
        existing.setFlightNo(transport.getFlightNo());
        existing.setContainerType(transport.getContainerType());
        existing.setContainerNo(transport.getContainerNo());
        existing.setSealNo(transport.getSealNo());
        existing.setPortOfLoading(transport.getPortOfLoading());
        existing.setPortOfDischarge(transport.getPortOfDischarge());
        existing.setEtd(transport.getEtd());
        existing.setEta(transport.getEta());
        existing.setActualEtd(transport.getActualEtd());
        existing.setActualEta(transport.getActualEta());
        existing.setFreightCharge(transport.getFreightCharge());
        existing.setFreightCurrency(transport.getFreightCurrency());
        existing.setLocalCharge(transport.getLocalCharge());
        existing.setOtherCharge(transport.getOtherCharge());
        existing.setIsFreightConfirmed(transport.getIsFreightConfirmed());
        existing.setFreightConfirmedAt(transport.getFreightConfirmedAt());
        existing.setSupplierId(transport.getSupplierId());
        existing.setStatus(transport.getStatus());
        return internationalTransportRepository.save(existing);
    }

    @Transactional(readOnly = true)
    public List<InternationalTransport> getInternationalTransportByBusinessNo(String businessNo) {
        return internationalTransportRepository.findByBusinessNo(businessNo);
    }

    // --- Domestic Transport ---

    public DomesticTransport createDomesticTransport(DomesticTransport transport) {
        log.info("Creating domestic transport for businessNo={}", transport.getBusinessNo());
        return domesticTransportRepository.save(transport);
    }

    public DomesticTransport updateDomesticTransport(Long id, DomesticTransport transport) {
        DomesticTransport existing = domesticTransportRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Domestic transport not found: " + id));
        existing.setTransportType(transport.getTransportType());
        existing.setVehiclePlate(transport.getVehiclePlate());
        existing.setVehicleType(transport.getVehicleType());
        existing.setDriverName(transport.getDriverName());
        existing.setDriverPhone(transport.getDriverPhone());
        existing.setPickupAddress(transport.getPickupAddress());
        existing.setPickupContact(transport.getPickupContact());
        existing.setPickupPhone(transport.getPickupPhone());
        existing.setPickupTime(transport.getPickupTime());
        existing.setDeliveryAddress(transport.getDeliveryAddress());
        existing.setDeliveryContact(transport.getDeliveryContact());
        existing.setDeliveryPhone(transport.getDeliveryPhone());
        existing.setDeliveryTime(transport.getDeliveryTime());
        existing.setPackageCount(transport.getPackageCount());
        existing.setWeight(transport.getWeight());
        existing.setEstimatedFee(transport.getEstimatedFee());
        existing.setActualFee(transport.getActualFee());
        existing.setCurrency(transport.getCurrency());
        existing.setIsCollection(transport.getIsCollection());
        existing.setCollectionAmount(transport.getCollectionAmount());
        existing.setIsConfirmed(transport.getIsConfirmed());
        existing.setPodUrl(transport.getPodUrl());
        existing.setCargoPhotoUrls(transport.getCargoPhotoUrls());
        existing.setAbnormalPhotos(transport.getAbnormalPhotos());
        existing.setAbnormalDesc(transport.getAbnormalDesc());
        existing.setSupplierId(transport.getSupplierId());
        existing.setStatus(transport.getStatus());
        return domesticTransportRepository.save(existing);
    }

    @Transactional(readOnly = true)
    public List<DomesticTransport> getDomesticTransportByBusinessNo(String businessNo) {
        return domesticTransportRepository.findByBusinessNo(businessNo);
    }
}
