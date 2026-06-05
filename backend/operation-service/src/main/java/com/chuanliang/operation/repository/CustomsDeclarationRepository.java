package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.CustomsDeclaration;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface CustomsDeclarationRepository extends JpaRepository<CustomsDeclaration, Long> {

    List<CustomsDeclaration> findByBusinessNo(String businessNo);

    Optional<CustomsDeclaration> findByDeclarationNo(String declarationNo);
}
