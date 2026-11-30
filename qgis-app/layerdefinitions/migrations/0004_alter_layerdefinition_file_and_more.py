import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("layerdefinitions", "0003_layerdefinition_tags"),
    ]

    operations = [
        migrations.AlterField(
            model_name="layerdefinition",
            name="file",
            field=models.FileField(
                help_text="A Layer Definition file. The filesize must be less than 5MB.",
                upload_to="layerdefinitions",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["qlr"]
                    )
                ],
                verbose_name="Layer Definition file",
            ),
        ),
        migrations.AlterField(
            model_name="layerdefinition",
            name="thumbnail_image",
            field=models.ImageField(
                help_text="Please upload an image that demonstrate this resource. Max size is 2MB.",
                upload_to="layerdefinitions",
                verbose_name="Thumbnail",
            ),
        ),
    ]
