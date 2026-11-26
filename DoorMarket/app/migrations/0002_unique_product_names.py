from django.db import migrations, models


def _normalize_product_name(value):
    return ' '.join((value or '').split()).casefold()


def fill_normalized_names(apps, schema_editor):
    Product = apps.get_model('app', 'Product')
    database = schema_editor.connection.alias
    used_names = set()

    for product in Product.objects.using(database).order_by('pk').only('pk', 'name').iterator():
        normalized = _normalize_product_name(product.name)
        candidate = normalized or '\x1fempty-{}'.format(product.pk)

        # Старые каталоги могут уже содержать одинаковые позиции. Оставляем
        # каждую запись и её заказы на месте, присваивая прежним дублям
        # отдельный служебный ключ. Новые дубли после миграции запрещены.
        if candidate in used_names:
            suffix = '\x1flegacy-{}'.format(product.pk)
            candidate = '{}{}'.format(normalized[:600 - len(suffix)], suffix)
            while candidate in used_names:
                suffix = '\x1flegacy-{}-{}'.format(product.pk, len(used_names))
                candidate = '{}{}'.format(normalized[:600 - len(suffix)], suffix)

        used_names.add(candidate)
        Product.objects.using(database).filter(pk=product.pk).update(normalized_name=candidate)


class Migration(migrations.Migration):

    dependencies = [
        ('app', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='normalized_name',
            field=models.CharField(editable=False, max_length=600, null=True),
        ),
        migrations.RunPython(fill_normalized_names, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='product',
            name='normalized_name',
            field=models.CharField(editable=False, max_length=600, unique=True),
        ),
    ]
