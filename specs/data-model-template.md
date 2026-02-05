# Data Model: [FEATURE NAME]

**Feature**: [Feature name and description]
**Date**: [Date of model creation]
**Author**: [Author name]

## Overview

[High-level description of the data model and its purpose in the feature]

## Entities

### [Entity Name]
**Description**: [What this entity represents]

**Fields**:
- `field_name`: [Data type] - [Description of what this field stores]
- `field_name`: [Data type] - [Description of what this field stores]

**Constraints**:
- [Any constraints on this entity, such as uniqueness, required fields, etc.]

**Relationships**:
- [Relationship to other entities, including cardinality (1:1, 1:many, many:many)]

**Validation Rules**:
- [Rules that apply to this entity's data]

**Indexing**:
- [Suggested indexes for performance]

### [Entity Name]
**Description**: [What this entity represents]

**Fields**:
- `field_name`: [Data type] - [Description of what this field stores]
- `field_name`: [Data type] - [Description of what this field stores]

**Constraints**:
- [Any constraints on this entity, such as uniqueness, required fields, etc.]

**Relationships**:
- [Relationship to other entities, including cardinality (1:1, 1:many, many:many)]

**Validation Rules**:
- [Rules that apply to this entity's data]

**Indexing**:
- [Suggested indexes for performance]

## Relationships

### [Relationship Name]
**Description**: [Description of the relationship between entities]

**Entities Involved**:
- [Entity 1]: [Cardinality]
- [Entity 2]: [Cardinality]

**Attributes**: [If this is a many-to-many relationship with attributes]
- [Attribute name]: [Data type] - [Description]

## Database Schema

```sql
-- [Table name]
CREATE TABLE [table_name] (
    [field_name] [data_type] [constraints],
    [field_name] [data_type] [constraints],
    ...
);
```

## API Contracts

### [Endpoint Name]
**Description**: [What this endpoint does]

**Request**:
```json
{
  "[field_name]": "[expected_value_type]"
}
```

**Response**:
```json
{
  "[field_name]": "[value_type]",
  "[field_name]": "[value_type]"
}
```

## State Diagrams

[If applicable, describe state changes for entities that have different states]

## Assumptions and Constraints

- [Assumption 1]: [Description]
- [Constraint 1]: [Description]

## Future Considerations

[Any planned extensions or modifications to the data model]