import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("processing_scripts", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="processingscript",
            name="file",
            field=models.FileField(
                help_text="A Python file. The filesize must be less than 1MB.",
                upload_to="processing_scripts/%Y",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["py"]
                    )
                ],
                verbose_name="Processing script file",
            ),
        ),
        migrations.AlterField(
            model_name="processingscript",
            name="thumbnail_image",
            field=models.ImageField(
                help_text="Please upload an image that demonstrate this Script. Max size is 2MB.",
                upload_to="processing_scripts/%Y",
                verbose_name="Thumbnail",
            ),
        ),
    ]
