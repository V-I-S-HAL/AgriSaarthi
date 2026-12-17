package com.agri.query.dto;

import java.math.BigDecimal;

public class CandidateConditionDto {
    private String condition;
    private BigDecimal confidence;
    private String scientificName;
    private String tamilName;
    private String category;
    private String symptoms;
    private String tnauGuideline;

    public CandidateConditionDto() {}

    public CandidateConditionDto(String condition, BigDecimal confidence, String scientificName,
                                 String tamilName, String category, String symptoms, String tnauGuideline) {
        this.condition = condition;
        this.confidence = confidence;
        this.scientificName = scientificName;
        this.tamilName = tamilName;
        this.category = category;
        this.symptoms = symptoms;
        this.tnauGuideline = tnauGuideline;
    }

    public String getCondition() { return condition; }
    public void setCondition(String condition) { this.condition = condition; }

    public BigDecimal getConfidence() { return confidence; }
    public void setConfidence(BigDecimal confidence) { this.confidence = confidence; }

    public String getScientificName() { return scientificName; }
    public void setScientificName(String scientificName) { this.scientificName = scientificName; }

    public String getTamilName() { return tamilName; }
    public void setTamilName(String tamilName) { this.tamilName = tamilName; }

    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }

    public String getSymptoms() { return symptoms; }
    public void setSymptoms(String symptoms) { this.symptoms = symptoms; }

    public String getTnauGuideline() { return tnauGuideline; }
    public void setTnauGuideline(String tnauGuideline) { this.tnauGuideline = tnauGuideline; }
}
