# Importamos la función exacta que ya creaste y guardaste
from conexion_db import ejecutar_comando

# ==============================================================================
# DEFINICIÓN DE CONSULTAS SQL POR TABLA
# ==============================================================================

CONSULTAS_TABLAS = {
    # ==========================================
    # 1. TABLAS MAESTRAS (INDEDPENDIENTES)
    # ==========================================
    "olist_customers": """
        ALTER TABLE olist_customers 
            ALTER COLUMN customer_id TYPE VARCHAR(50),
            ALTER COLUMN customer_unique_id TYPE VARCHAR(50),
            ALTER COLUMN customer_zip_code_prefix TYPE VARCHAR(10), 
            ALTER COLUMN customer_city TYPE VARCHAR(100),
            ALTER COLUMN customer_state TYPE VARCHAR(2);
        ALTER TABLE olist_customers ADD PRIMARY KEY (customer_id);
    """,

    "olist_sellers": """
        ALTER TABLE olist_sellers 
            ALTER COLUMN seller_id TYPE VARCHAR(50),
            ALTER COLUMN seller_zip_code_prefix TYPE VARCHAR(10), 
            ALTER COLUMN seller_city TYPE VARCHAR(100),
            ALTER COLUMN seller_state TYPE VARCHAR(2);
        ALTER TABLE olist_sellers ADD PRIMARY KEY (seller_id);
    """,

    "olist_products": """
        ALTER TABLE olist_products 
            ALTER COLUMN product_id TYPE VARCHAR(50),
            ALTER COLUMN product_category_name TYPE VARCHAR(100),
            ALTER COLUMN product_name_lenght TYPE INT USING NULLIF(product_name_lenght, '')::integer,
            ALTER COLUMN product_description_lenght TYPE INT USING NULLIF(product_description_lenght, '')::integer,
            ALTER COLUMN product_photos_qty TYPE INT USING NULLIF(product_photos_qty, '')::integer,
            ALTER COLUMN product_weight_g TYPE INT USING NULLIF(product_weight_g, '')::integer,
            ALTER COLUMN product_length_cm TYPE INT USING NULLIF(product_length_cm, '')::integer,
            ALTER COLUMN product_height_cm TYPE INT USING NULLIF(product_height_cm, '')::integer,
            ALTER COLUMN product_width_cm TYPE INT USING NULLIF(product_width_cm, '')::integer;
        ALTER TABLE olist_products ADD PRIMARY KEY (product_id);
    """,

    "product_category_name_translation": """
        ALTER TABLE product_category_name_translation 
            ALTER COLUMN product_category_name TYPE VARCHAR(100),
            ALTER COLUMN product_category_name_english TYPE VARCHAR(100);
        ALTER TABLE product_category_name_translation ADD PRIMARY KEY (product_category_name);
    """,

    "olist_geolocation": """
        ALTER TABLE olist_geolocation
            ALTER COLUMN geolocation_zip_code_prefix TYPE VARCHAR(10),
            ALTER COLUMN geolocation_lat TYPE NUMERIC USING geolocation_lat::numeric,
            ALTER COLUMN geolocation_lng TYPE NUMERIC USING geolocation_lng::numeric,
            ALTER COLUMN geolocation_city TYPE VARCHAR(100),
            ALTER COLUMN geolocation_state TYPE VARCHAR(2);
        -- Nota: No se asigna clave primaria simple porque un código postal tiene múltiples coordenadas
    """,

    # ==========================================
    # 2. COLUMNA VERTEBRAL (DEPENDE DE CLIENTES)
    # ==========================================
    "olist_orders": """
        ALTER TABLE olist_orders 
            ALTER COLUMN order_id TYPE VARCHAR(50),
            ALTER COLUMN customer_id TYPE VARCHAR(50),
            ALTER COLUMN order_status TYPE VARCHAR(20),
            ALTER COLUMN order_purchase_timestamp TYPE TIMESTAMP USING order_purchase_timestamp::timestamp,
            ALTER COLUMN order_approved_at TYPE TIMESTAMP USING NULLIF(order_approved_at, '')::timestamp,
            ALTER COLUMN order_delivered_carrier_date TYPE TIMESTAMP USING NULLIF(order_delivered_carrier_date, '')::timestamp,
            ALTER COLUMN order_delivered_customer_date TYPE TIMESTAMP USING NULLIF(order_delivered_customer_date, '')::timestamp,
            ALTER COLUMN order_estimated_delivery_date TYPE TIMESTAMP USING order_estimated_delivery_date::timestamp;
        
        ALTER TABLE olist_orders ADD PRIMARY KEY (order_id);
        
        ALTER TABLE olist_orders 
            ADD CONSTRAINT fk_orders_customers 
            FOREIGN KEY (customer_id) REFERENCES olist_customers(customer_id);
    """,

    # ==========================================
    # 3. TABLAS DEPENDIENTES DE ÓRDENES
    # ==========================================
    "olist_order_payments": """
        ALTER TABLE olist_order_payments 
            ALTER COLUMN order_id TYPE VARCHAR(50),
            ALTER COLUMN payment_sequential TYPE INT USING payment_sequential::integer,
            ALTER COLUMN payment_type TYPE VARCHAR(20),
            ALTER COLUMN payment_installments TYPE INT USING payment_installments::integer,
            ALTER COLUMN payment_value TYPE NUMERIC(10, 2) USING payment_value::numeric(10, 2);
            
        ALTER TABLE olist_order_payments ADD PRIMARY KEY (order_id, payment_sequential);
        ALTER TABLE olist_order_payments 
            ADD CONSTRAINT fk_payments_orders FOREIGN KEY (order_id) REFERENCES olist_orders(order_id);
    """,

    "olist_order_reviews": """
        ALTER TABLE olist_order_reviews 
            ALTER COLUMN review_id TYPE VARCHAR(50),
            ALTER COLUMN order_id TYPE VARCHAR(50),
            ALTER COLUMN review_score TYPE INT USING review_score::integer,
            ALTER COLUMN review_comment_title TYPE TEXT,
            ALTER COLUMN review_comment_message TYPE TEXT,
            ALTER COLUMN review_creation_date TYPE TIMESTAMP USING review_creation_date::timestamp,
            ALTER COLUMN review_answer_timestamp TYPE TIMESTAMP USING review_answer_timestamp::timestamp;
            
        ALTER TABLE olist_order_reviews ADD PRIMARY KEY (review_id, order_id);
        ALTER TABLE olist_order_reviews 
            ADD CONSTRAINT fk_reviews_orders FOREIGN KEY (order_id) REFERENCES olist_orders(order_id);
    """,

    # ==========================================
    # 4. TABLA CENTRAL RELACIONAL (CRUZA TODO)
    # ==========================================
    "olist_order_items": """
        ALTER TABLE olist_order_items 
            ALTER COLUMN order_id TYPE VARCHAR(50),
            ALTER COLUMN order_item_id TYPE INT USING order_item_id::integer,
            ALTER COLUMN product_id TYPE VARCHAR(50),
            ALTER COLUMN seller_id TYPE VARCHAR(50),
            ALTER COLUMN shipping_limit_date TYPE TIMESTAMP USING shipping_limit_date::timestamp,
            ALTER COLUMN price TYPE NUMERIC(10, 2) USING price::numeric(10, 2),
            ALTER COLUMN freight_value TYPE NUMERIC(10, 2) USING freight_value::numeric(10, 2);
            
        ALTER TABLE olist_order_items ADD PRIMARY KEY (order_id, order_item_id);
        ALTER TABLE olist_order_items 
            ADD CONSTRAINT fk_items_orders FOREIGN KEY (order_id) REFERENCES olist_orders(order_id),
            ADD CONSTRAINT fk_items_products FOREIGN KEY (product_id) REFERENCES olist_products(product_id) NOT VALID,
            ADD CONSTRAINT fk_items_sellers FOREIGN KEY (seller_id) REFERENCES olist_sellers(seller_id) NOT VALID;
    """
}

# ==============================================================================
# ORQUESTADOR (Ejecución controlada e incremental)
# ==============================================================================


def aplicar_esquema_relacional():
    print("🚀 Iniciando la estructuración relacional en Neon...")

    # Recorremos tu diccionario en el orden seguro de dependencias
    for tabla, query_sql in CONSULTAS_TABLAS.items():
        print(f"⏳ Modificando estructura de: {tabla}...")

        # Llamamos directamente a TU función importada
        exito = ejecutar_comando(query_sql)

        if exito:
            print(f"✅ ¡{tabla} completada con éxito!\n")
        else:
            print(
                f"❌ Error al procesar {tabla}. Deteniendo el script por seguridad para revisar Neon.")
            break


if __name__ == "__main__":
    aplicar_esquema_relacional()
