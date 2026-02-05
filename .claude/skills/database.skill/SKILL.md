---
name: database-skill
description: Design and manage databases with tables, migrations, and scalable schema architecture.
---

# Database Design & Management

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Normalize data (avoid duplication)
   - Define primary and foreign keys
   - Plan indexes for performance

2. **Create Tables**
   - Use appropriate data types
   - Apply constraints (NOT NULL, UNIQUE)
   - Set default values
   - Maintain naming consistency

3. **Database Migrations**
   - Version-control schema changes
   - Write up and down migrations
   - Avoid destructive changes
   - Test migrations before production

4. **Relationships**
   - One-to-one, one-to-many, many-to-many
   - Use junction tables where required
   - Enforce referential integrity
   - Apply cascading rules carefully

5. **Optimization**
   - Add indexes on frequently queried fields
   - Avoid over-indexing
   - Monitor query performance
   - Use transactions for critical operations

## Best Practices
- Keep schemas simple and scalable
- Never edit production tables manually
- Use migrations for every change
- Backup before schema updates
- Follow consistent naming conventions
- Document schema decisions

## Example Structure
```sql
-- Users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Migration example
ALTER TABLE users
ADD COLUMN is_active BOOLEAN DEFAULT true;
