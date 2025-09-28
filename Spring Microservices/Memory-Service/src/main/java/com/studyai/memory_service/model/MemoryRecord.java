package com.studyai.memory_service.model;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

@Document(collection = "ai_user_memories")
@Data
@AllArgsConstructor
@NoArgsConstructor
public class MemoryRecord {
    @Id
    private String id;
    private String userId;
    private String content;
    private String timestamp;

}
