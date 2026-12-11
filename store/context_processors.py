 
def counter(request):
    cart_count = 0

    if 'admin' in request.path:
        return {}

    try:
        if request.user.is_authenticated:
            cart_items = CartItem.objects.filter(
                user=request.user,
                is_active=True
            )
        else:
            session_key = request.session.session_key

            if session_key:
                cart = Cart.objects.filter(
                    cart_id=session_key
                ).first()

                if cart:
                    cart_items = CartItem.objects.filter(
                        cart=cart,
                        is_active=True
                    )
                else:
                    cart_items = CartItem.objects.none()
            else:
                cart_items = CartItem.objects.none()

        for cart_item in cart_items:
            cart_count += cart_item.quantity

    except Exception:
        cart_count = 0

    return {'cart_count': cart_count}
