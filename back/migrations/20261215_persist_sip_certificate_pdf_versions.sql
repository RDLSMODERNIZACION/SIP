create schema if not exists sip_private;
revoke all on schema sip_private from public, anon, authenticated;
create table sip_private.certificate_pdfs (
    version uuid primary key,
    certificate_id uuid not null references public.certificates(id) on delete cascade,
    file_name text not null,
    content bytea not null check (substring(content from 1 for 5) = decode('255044462d','hex')),
    stored_at timestamptz not null default now()
);
create index certificate_pdfs_certificate_id_idx on sip_private.certificate_pdfs(certificate_id);
revoke all on table sip_private.certificate_pdfs from public, anon, authenticated;
alter table sip_private.certificate_pdfs enable row level security;
