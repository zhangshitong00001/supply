package com.chuanliang.operation.service;

import com.chuanliang.operation.entity.CustomsDeclaration;
import com.chuanliang.operation.entity.CustomsDeclarationItem;
import com.chuanliang.operation.repository.CustomsDeclarationItemRepository;
import com.chuanliang.operation.repository.CustomsDeclarationRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class CustomsService {

    private final CustomsDeclarationRepository customsDeclarationRepository;
    private final CustomsDeclarationItemRepository customsDeclarationItemRepository;

    public CustomsDeclaration createCustomsDeclaration(CustomsDeclaration declaration) {
        log.info("Creating customs declaration for businessNo={}", declaration.getBusinessNo());
        return customsDeclarationRepository.save(declaration);
    }

    public CustomsDeclarationItem addDeclarationItem(CustomsDeclarationItem item) {
        log.info("Adding customs declaration item for declarationId={}", item.getDeclarationId());
        return customsDeclarationItemRepository.save(item);
    }

    @Transactional(readOnly = true)
    public List<CustomsDeclaration> getDeclarationsByBusinessNo(String businessNo) {
        return customsDeclarationRepository.findByBusinessNo(businessNo);
    }

    @Transactional(readOnly = true)
    public List<CustomsDeclarationItem> getDeclarationItems(Long declarationId) {
        return customsDeclarationItemRepository.findByDeclarationId(declarationId);
    }

    /**
     * Stub: Sync declaration to cloud customs system.
     */
    public void syncToCloudCustoms(Long declarationId) {
        log.info("Stub: Syncing declaration {} to cloud customs system", declarationId);
        // TODO: Implement cloud customs API integration
    }

    /**
     * Stub: Send tax confirmation notification.
     */
    public void sendTaxConfirmation(Long declarationId) {
        log.info("Stub: Sending tax confirmation for declaration {}", declarationId);
        // TODO: Implement notification/payment integration
    }
}
