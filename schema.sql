create table if not exists products (
    id bigint generated always as identity primary key,
    name text not null,
    price numeric(12, 2) not null check (price > 0),
    category text not null,
    in_stock boolean not null default true
)