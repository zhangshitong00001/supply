package com.chuanliang.finance.repository;

import com.chuanliang.finance.entity.AccountsPayable;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface AccountsPayableRepository extends JpaRepository<AccountsPayable, Long>,
        JpaSpecificationExecutor<AccountsPayable> {

    Optional<AccountsPayable> findByApNo(String apNo);

    List<AccountsPayable> findByBusinessNo(String businessNo);

    Page<AccountsPayable> findBySupplierId(Long supplierId, Pageable pageable);

    Page<AccountsPayable> findByStatus(String status, Pageable pageable);

    Page<AccountsPayable> findByBusinessNo(String businessNo, Pageable pageable);

    boolean existsByApNo(String apNo);
}
