import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("models", "0009_model_dependencies"),
    ]

    operations = [
        migrations.AlterField(
            model_name="model",
            name="file",
            field=models.FileField(
                help_text="A Model file. The filesize must be less than 1MB.",
                upload_to="models/%Y",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["model3", "zip"]
                    )
                ],
                verbose_name="Model file",
            ),
        ),
        migrations.AlterField(
            model_name="model",
            name="thumbnail_image",
            field=models.ImageField(
                help_text="Please upload an image that demonstrate this Model. Max size is 2MB.",
                upload_to="models/%Y",
                verbose_name="Thumbnail",
            ),
        ),
    ]
