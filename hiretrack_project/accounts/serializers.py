
from django.contrib.auth import get_user_model
from rest_framework import serializers

from .models import CandidateProfile, RecruiterProfile

User = get_user_model()


# --------------------------------
# Candidate Registration Serializer
# --------------------------------

class CandidateRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    phone = serializers.CharField(
        required=False,
        allow_blank=True
    )

    skills = serializers.CharField(
        required=False,
        allow_blank=True
    )

    experience = serializers.IntegerField(
        required=False,
        min_value=0,
        default=0
    )

    location = serializers.CharField(
        required=False,
        allow_blank=True
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",
            "phone",
            "skills",
            "experience",
            "location"
        ]

    def create(self, validated_data):

        profile_data = {
            key: validated_data.pop(key, "")
            for key in [
                "phone",
                "skills",
                "experience",
                "location"
            ]
        }

        user = User.objects.create_user(
            **validated_data,
            role=User.CANDIDATE
        )

        CandidateProfile.objects.create(
            user=user,
            **profile_data
        )

        return user


# --------------------------------
# Recruiter Registration Serializer
# --------------------------------


class RecruiterRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    company_name = serializers.CharField()
    designation = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = User
        fields = [
            "id", "username", "email", "password",
            "company_name", "designation"
        ]

    def create(self, validated_data):
        company = validated_data.pop("company_name")
        designation = validated_data.pop("designation", "")

        user = User.objects.create_user(
            **validated_data,
            role=User.RECRUITER
        )

        RecruiterProfile.objects.create(
            user=user,
            company_name=company,
            designation=designation
        )

        return user

    def to_representation(self, instance):
        profile = instance.recruiter_profile

        return {
            "id": instance.id,
            "username": instance.username,
            "email": instance.email,
            "company_name": profile.company_name,
            "designation": profile.designation
        }


# --------------------------------
# Candidate Profile Serializer
# --------------------------------

class CandidateProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CandidateProfile
        fields = [
            "phone",
            "skills",
            "experience",
            "location"
        ]


# --------------------------------
# Recruiter Profile Serializer
# --------------------------------

class RecruiterProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = RecruiterProfile
        fields = [
            "company_name",
            "designation"
        ]


# --------------------------------
# Main Profile Serializer
# --------------------------------

class ProfileSerializer(serializers.ModelSerializer):

    candidate_profile = CandidateProfileSerializer(
        required=False
    )

    recruiter_profile = RecruiterProfileSerializer(
        required=False
    )

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "role",
            "candidate_profile",
            "recruiter_profile"
        ]

        read_only_fields = [
            "id",
            "role"
        ]

    def update(self, instance, validated_data):

        candidate_data = validated_data.pop(
            "candidate_profile",
            {}
        )

        recruiter_data = validated_data.pop(
            "recruiter_profile",
            {}
        )

        # Update User information
        instance = super().update(
            instance,
            validated_data
        )

        # Update Candidate Profile
        if instance.role == User.CANDIDATE and candidate_data:

            profile = instance.candidate_profile

            for field, value in candidate_data.items():
                setattr(profile, field, value)

            profile.save()

        # Update Recruiter Profile
        elif instance.role == User.RECRUITER and recruiter_data:

            profile = instance.recruiter_profile

            for field, value in recruiter_data.items():
                setattr(profile, field, value)

            profile.save()

        return instance
