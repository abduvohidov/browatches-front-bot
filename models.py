from signal import default_int_handler
from tortoise.models import Model
from tortoise import fields
from datetime import datetime


class User(Model):
    """Модель пользователя для хранения информации о пользователях бота"""
    
    id = fields.IntField(pk=True)
    telegram_id = fields.BigIntField(unique=True, description="Telegram ID пользователя")
    username = fields.CharField(max_length=255, null=True, description="Username пользователя")
    first_name = fields.CharField(max_length=255, null=True, description="Имя пользователя")
    last_name = fields.CharField(max_length=255, null=True, description="Фамилия пользователя")
    language_code = fields.CharField(max_length=10, null=True, description="Код языка пользователя")
    is_bot = fields.BooleanField(default=False, description="Является ли пользователь ботом")
    is_premium = fields.BooleanField(default=False, description="Имеет ли пользователь Telegram Premium")
    
    # Метаданные
    created_at = fields.DatetimeField(auto_now_add=True, description="Дата создания записи")
    updated_at = fields.DatetimeField(auto_now=True, description="Дата последнего обновления")
    last_activity = fields.DatetimeField(null=True, description="Дата последней активности")
    
    # Статистика
    total_orders = fields.IntField(default=0, description="Общее количество заказов")
    total_spent = fields.DecimalField(max_digits=10, decimal_places=2, default=0, description="Общая сумма потраченная пользователем")
    
    # Настройки
    is_blocked = fields.BooleanField(default=False, description="Заблокирован ли пользователь")
    is_admin = fields.BooleanField(default=False, description="Является ли пользователь администратором")
    
    class Meta:
        table = "users"
        table_description = "Пользователи бота"
    
    def __str__(self):
        return f"User({self.telegram_id}, {self.username or self.first_name})"
    
    @classmethod
    async def get_or_create_user(cls, telegram_user):
        """Создать или получить пользователя по данным из Telegram"""
        user, created = await cls.get_or_create(
            telegram_id=telegram_user.id,
            defaults={
                'username': telegram_user.username,
                'first_name': telegram_user.first_name,
                'last_name': telegram_user.last_name,
                'language_code': telegram_user.language_code,
                'is_bot': telegram_user.is_bot,
                'is_premium': getattr(telegram_user, 'is_premium', False),
                'last_activity': datetime.now()
            }
        )
        
        # Обновляем активность при каждом обращении
        if not created:
            user.last_activity = datetime.now()
            await user.save()
        
        return user, created
    
    async def update_activity(self):
        """Обновить время последней активности"""
        self.last_activity = datetime.now()
        await self.save()
    
    async def increment_orders(self, amount=0):
        """Увеличить количество заказов и потраченную сумму"""
        self.total_orders += 1
        if amount > 0:
            self.total_spent += amount
        await self.save()


class Order(Model):
    """Модель заказа для хранения информации о заказах пользователей"""
    
    id = fields.IntField(pk=True)
    order_number = fields.CharField(max_length=255, unique=True, description="Номер заказа")
    user = fields.ForeignKeyField('models.User', related_name='orders', description="Пользователь, сделавший заказ")
    status = fields.CharField(max_length=20, default='pending', description="Статус заказа")
    items = fields.JSONField(description="Список товаров в заказе", default=list)
    
    customer_name = fields.CharField(max_length=255, description="Имя заказчика")
    customer_phone = fields.CharField(max_length=20, description="Телефон заказчика")
    lat = fields.DecimalField(max_digits=9, decimal_places=6, null=True, description="Широта")
    long = fields.DecimalField(max_digits=9, decimal_places=6, null=True, description="Долгота")
    
    created_at = fields.DatetimeField(auto_now_add=True, description="Дата создания заказа")
    updated_at = fields.DatetimeField(auto_now=True, description="Дата последнего обновления")
    processed_at = fields.DatetimeField(null=True, description="Дата обработки заказа")
    
    class Meta:
        table = "orders"
        table_description = "Заказы пользователей"
    
    def __str__(self):
        return f"Order({self.order_number}, {self.customer_name}, {self.status})"
    
    @classmethod
    async def create_order(cls, user, order_data):
        """Создать новый заказ"""
        # Генерируем уникальный номер заказа
        import uuid
        order_number = f"ORD-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
        
        order = await cls.create(
            user=user,
            order_number=order_number,
            items=order_data['items'],
            customer_name=order_data['customer_name'],
            customer_phone=order_data['customer_phone'],
            lat=order_data['lat'],
            long=order_data['long'],
        )
        
        # Обновляем статистику пользователя
        await user.increment_orders(len(order_data['items']))
        
        return order
    
    async def update_status(self, new_status):
        """Обновить статус заказа"""
        self.status = new_status
        
        # Устанавливаем соответствующие временные метки
        now = datetime.now()
        if new_status == 'processed' and not self.processed_at:
            self.processed_at = now
        
        await self.save()
    


