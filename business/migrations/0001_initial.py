from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("slug", models.SlugField(blank=True, max_length=140, unique=True)),
                ("category", models.CharField(
                    choices=[
                        ("Hardwood", "Hardwood"),
                        ("Softwood", "Softwood"),
                        ("Industrial Timber", "Industrial Timber"),
                        ("Other", "Other"),
                    ],
                    default="Other",
                    max_length=40,
                )),
                ("short_description", models.CharField(max_length=220)),
                ("description", models.TextField(blank=True)),
                ("image", models.ImageField(blank=True, null=True, upload_to="products/")),
                ("is_available", models.BooleanField(default=True)),
                ("featured", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["-featured", "-created_at"],
            },
        ),
        migrations.CreateModel(
            name="Enquiry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("company", models.CharField(blank=True, max_length=160)),
                ("phone", models.CharField(max_length=30)),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("state", models.CharField(max_length=80)),
                ("city", models.CharField(blank=True, max_length=100)),
                ("product", models.CharField(blank=True, max_length=160)),
                ("quantity", models.CharField(blank=True, max_length=120)),
                ("details", models.TextField(blank=True)),
                ("status", models.CharField(
                    choices=[
                        ("New", "New"),
                        ("Contacted", "Contacted"),
                        ("Quoted", "Quoted"),
                        ("Closed", "Closed"),
                    ],
                    default="New",
                    max_length=20,
                )),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("admin_notes", models.TextField(blank=True)),
            ],
            options={
                "ordering": ["-created_at"],
            },
        ),
        migrations.CreateModel(
            name="SiteSettings",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("company_name", models.CharField(default="PEETHA", max_length=100)),
                ("tagline", models.CharField(default="Timber & Wood Supply", max_length=180)),
                ("business_email", models.EmailField(blank=True, max_length=254)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("whatsapp_number", models.CharField(
                    blank=True,
                    help_text="Country code + number, digits only. Example: 919876543210",
                    max_length=20,
                )),
                ("address", models.TextField(blank=True)),
                ("about_text", models.TextField(blank=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
    ]
