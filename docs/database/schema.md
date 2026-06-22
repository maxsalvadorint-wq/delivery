# Esquema de Base de Datos

## Tablas iniciales

- `users`
- `restaurants`
- `products`
- `orders`
- `order_items`

## Relaciones

- Un usuario puede administrar varios restaurantes.
- Un restaurante tiene muchos productos.
- Un restaurante tiene muchos pedidos.
- Un pedido tiene muchos items.
- Cada item apunta a un producto.
