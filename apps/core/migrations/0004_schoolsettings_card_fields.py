from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0003_schoolsettings_telegram_admin_chat_id_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="schoolsettings",
            name="tagline",
            field=models.CharField(blank=True, max_length=150, verbose_name="ចំណងជើងរង"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="email",
            field=models.EmailField(blank=True, max_length=254, verbose_name="អ៊ីមែល"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="page",
            field=models.CharField(blank=True, max_length=200, verbose_name="ទំព័រ"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="director_name",
            field=models.CharField(blank=True, max_length=150, verbose_name="ឈ្មោះនាយក"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="director_signature",
            field=models.ImageField(blank=True, upload_to="school/signatures/", verbose_name="ហត្ថលេខានាយក"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="card_start_date",
            field=models.DateField(blank=True, null=True, verbose_name="ថ្ងៃចាប់ផ្តើមកាត"),
        ),
        migrations.AddField(
            model_name="schoolsettings",
            name="card_end_date",
            field=models.DateField(blank=True, null=True, verbose_name="ថ្ងៃផុតកំណត់កាត"),
        ),
    ]
