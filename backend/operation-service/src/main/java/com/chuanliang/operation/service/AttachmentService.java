package com.chuanliang.operation.service;

import com.chuanliang.operation.entity.Attachment;
import com.chuanliang.operation.repository.AttachmentRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class AttachmentService {

    private final AttachmentRepository attachmentRepository;

    /**
     * Stub: Upload file and create attachment record.
     * TODO: Implement actual file storage (MinIO/S3/local).
     */
    public Attachment uploadFile(MultipartFile file, String businessNo, String category, Long uploadedBy) {
        log.info("Stub: Uploading file '{}' for businessNo={}, category={}", file.getOriginalFilename(), businessNo, category);

        String fileUrl = "/mock/uploads/" + businessNo + "/" + file.getOriginalFilename();

        Attachment attachment = Attachment.builder()
                .businessNo(businessNo)
                .attachmentType(detectAttachmentType(file.getOriginalFilename()))
                .category(category)
                .fileName(file.getOriginalFilename())
                .fileSize(file.getSize())
                .fileUrl(fileUrl)
                .uploadedBy(uploadedBy)
                .build();

        return attachmentRepository.save(attachment);
    }

    @Transactional(readOnly = true)
    public List<Attachment> listByBusinessNo(String businessNo) {
        return attachmentRepository.findByBusinessNo(businessNo);
    }

    public void deleteAttachment(Long id) {
        log.info("Deleting attachment id={}", id);
        attachmentRepository.deleteById(id);
    }

    private String detectAttachmentType(String fileName) {
        if (fileName == null) return "UNKNOWN";
        String lower = fileName.toLowerCase();
        if (lower.endsWith(".pdf")) return "PDF";
        if (lower.endsWith(".jpg") || lower.endsWith(".jpeg") || lower.endsWith(".png") || lower.endsWith(".gif"))
            return "IMAGE";
        if (lower.endsWith(".xlsx") || lower.endsWith(".xls")) return "EXCEL";
        if (lower.endsWith(".docx") || lower.endsWith(".doc")) return "WORD";
        return "UNKNOWN";
    }
}
