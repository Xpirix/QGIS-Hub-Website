import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("geopackages", "0011_alter_geopackage_file"),
    ]

    operations = [
        migrations.AlterField(
            model_name="geopackage",
            name="file",
            field=models.FileField(
                help_text="A GeoPackage file. The filesize must be less than 5MB.",
                upload_to="geopackages/%Y",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["gpkg", "zip"]
                    )
                ],
                verbose_name="GeoPackage file",
            ),
        ),
        migrations.AlterField(
            model_name="geopackage",
            name="thumbnail_image",
            field=models.ImageField(
                help_text="Please upload an image that demonstrate this resource. Max size is 2MB.",
                upload_to="geopackages/%Y",
                verbose_name="Thumbnail",
            ),
        ),
    ]
