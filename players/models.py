# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Golfers(models.Model):
    idgolfers = models.IntegerField(db_column='idGolfers', primary_key=True)  # Field name made lowercase.
    firstname = models.CharField(db_column='FirstName', max_length=45)  # Field name made lowercase.
    lastname = models.CharField(db_column='LastName', max_length=45)  # Field name made lowercase.
    telno = models.CharField(db_column='Telephone', max_length=16, blank=True, null=True)  # Field name made lowercase.
    emailaddr = models.CharField(db_column='EmailAddr', max_length=45)  # Field name made lowercase.
    ghin = models.IntegerField(db_column='GHIN')  # Field name made lowercase.
    gindex = models.FloatField(blank=True, null=True)
    active = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'golfers'


class Golfscores(models.Model):
    idscore = models.IntegerField(db_column='idScore', primary_key=True)  # Field name made lowercase.
    idgolfer = models.IntegerField(db_column='idGolfer')  # Field name made lowercase.
    scoredate = models.DateField(db_column='scoreDate')  # Field name made lowercase.
    tee = models.IntegerField(db_column='Tee')  # Field name made lowercase.
    score = models.IntegerField()
    handicap = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'golfscores'


class Holescores(models.Model):
    idscore = models.IntegerField(db_column='idScore', primary_key=True)  # Field name made lowercase.
    scorearray = models.TextField()

    class Meta:
        managed = False
        db_table = 'holescores'


class Money(models.Model):
    idmoney = models.IntegerField(db_column='idMoney', primary_key=True)  # Field name made lowercase.
    idgolfer = models.IntegerField(db_column='idGolfer')  # Field name made lowercase.
    scoredate = models.DateField(db_column='scoreDate')  # Field name made lowercase.
    front = models.IntegerField()
    back = models.IntegerField()
    skins = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'money'
