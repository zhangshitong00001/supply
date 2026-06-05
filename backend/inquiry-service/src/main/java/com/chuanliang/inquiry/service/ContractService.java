package com.chuanliang.inquiry.service;

import com.chuanliang.common.exception.BusinessException;
import com.chuanliang.common.util.BusinessNoGenerator;
import com.chuanliang.inquiry.entity.SalesContract;
import com.chuanliang.inquiry.repository.SalesContractRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.Set;

@Slf4j
@Service
@RequiredArgsConstructor
@Transactional
public class ContractService {

    private final SalesContractRepository salesContractRepository;
    private final BusinessNoGenerator businessNoGenerator;

    /**
     * Valid status transitions for contracts.
     */
    private static final Set<String> VALID_STATUSES = Set.of(
            "DRAFT", "PENDING_SIGN", "SIGNED", "EXECUTING", "COMPLETED", "TERMINATED"
    );

    /**
     * Create a new sales contract.
     */
    public SalesContract createContract(SalesContract contract) {
        String contractNo = businessNoGenerator.generateBusinessNo("SC");
        contract.setContractNo(contractNo);
        if (contract.getStatus() == null) {
            contract.setStatus("DRAFT");
        }
        SalesContract saved = salesContractRepository.save(contract);
        log.info("Created sales contract: {}", contractNo);
        return saved;
    }

    /**
     * List contracts with optional filters.
     */
    @Transactional(readOnly = true)
    public Page<SalesContract> listContracts(Long customerId, String status, Pageable pageable) {
        if (customerId != null && status != null) {
            return salesContractRepository.findByCustomerIdAndStatus(customerId, status, pageable);
        } else if (customerId != null) {
            return salesContractRepository.findByCustomerId(customerId, pageable);
        } else if (status != null) {
            return salesContractRepository.findByStatus(status, pageable);
        }
        return salesContractRepository.findAll(pageable);
    }

    /**
     * Get contract detail by contract number.
     */
    @Transactional(readOnly = true)
    public SalesContract getByContractNo(String contractNo) {
        return salesContractRepository.findByContractNo(contractNo)
                .orElseThrow(() -> new BusinessException(404, "Contract not found: " + contractNo));
    }

    /**
     * Update contract status with validation.
     */
    public SalesContract updateStatus(Long contractId, String status) {
        if (!VALID_STATUSES.contains(status)) {
            throw new BusinessException(400, "Invalid contract status: " + status + ". Valid values: " + VALID_STATUSES);
        }

        SalesContract contract = salesContractRepository.findById(contractId)
                .orElseThrow(() -> new BusinessException(404, "Contract not found: " + contractId));

        log.info("Updating contract {} status: {} -> {}", contract.getContractNo(), contract.getStatus(), status);
        contract.setStatus(status);
        return salesContractRepository.save(contract);
    }
}
