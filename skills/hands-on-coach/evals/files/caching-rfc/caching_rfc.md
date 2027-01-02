# RFC: Product Catalog Caching

## Section 2: Goals & Scope
We will add Redis caching to the catalog API so responses are very fast and scalable across all endpoints.

## Section 3: Invalidation Strategy
Whenever a product is updated in PostgreSQL, the service updates the DB row and deletes the corresponding Redis key.
