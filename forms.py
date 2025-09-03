from django import forms

class Login (forms.Form):
    user_name = forms.CharField(
        label="user_name",
        min_length=3,max_length=15,
        widget=forms.TextInput(attrs={"palceholder":"Enter The Name",
        "class":"form-contorl"})
    )
    password = forms.CharField(
        label="password",
        min_length=3,max_length=15,
        widget=forms.PasswordInput(attrs={"palceholder":"Enter The password",
        "class":"form-contorl"})
    )

class Registration(forms.Form):
    name = forms.CharField(
        label="name",
        min_length=3, max_length=10,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter the name",
            "class": "form-control"  
        })
    )
    age = forms.IntegerField(
        label="age",
        min_value=15, max_value=60,
        widget=forms.NumberInput(attrs={
            "placeholder": "Enter the age",
            "class": "form-control"
        })
    )
    gmail = forms.EmailField(
        label="gmail",
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter the gmail",
            "class": "form-control"
        })
    )
    password = forms.CharField(
        label="password",
        min_length=3, max_length=10,
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter the password",
            "class": "form-control"
        })
    )
    gender = forms.ChoiceField(
        label="gender",
        choices=[
            ("male", "male"),
            ("female", "female"),
            ("others", "others")
        ],
        widget=forms.RadioSelect(attrs={
            "class": "radio-class"  
        })
    )
    address = forms.CharField(
        label= "address",
        min_length= 20, max_length= 50,
        widget=forms.TextInput(attrs={
            "placeholder":"Enter The Address"
                                      
        })
    )
