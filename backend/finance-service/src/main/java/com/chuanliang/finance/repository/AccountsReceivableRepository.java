package com.chuanliang.finance.repository;

import com.chuanliang.finance.entity.AccountsReceivable;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface AccountsReceivableRepository extends JpaRepository<AccountsReceivable, Long>,
        JpaSpecificationExecutor<AccountsReceivable> {

    Optional<AccountsReceivable> findByArNo(String arNo);

    List<AccountsReceivable> findByBusinessNo(String businessNo);

    Page<AccountsReceivable> findByCustomerId(Long customerId, Pageable pageable);

    Page<AccountsReceivable> findByStatus(String status, Pageable pageable);

    Page<AccountsReceivable> findByCustomerIdAndStatus(Long customerId, String status, Pageable pageable);

    Page<AccountsReceivable> findByBusinessNo(String businessNo, Pageable pageable);

    boolean existsByArNo(String arNo);
}
