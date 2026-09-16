# Managed by Port workflow - BigQuery table request
# Project: {{GCP_PROJECT}}
# Dataset: {{DATASET_ID}}
# Table: {{TABLE_NAME}}

resource "google_bigquery_table" "{{TABLE_RESOURCE_NAME}}" {
  project    = "{{GCP_PROJECT}}"
  dataset_id = "{{DATASET_ID}}"
  table_id   = "{{TABLE_NAME}}"

  description = "{{DESCRIPTION}}"

  labels = {
    op-asset-owner    = "{{OP_ASSET_OWNER}}"
    ogd-origen-tabla  = "{{OGD_ORIGEN_TABLA}}"
    op-capa           = "{{OP_CAPA}}"
    op-ambiente       = "{{ENVIRONMENT}}"
  }

  {{PARTITION_BLOCK}}
}
