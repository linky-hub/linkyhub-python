# MailPostalAddressSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**postal_address** | **str** |  | 

## Example

```python
from linkyhub_api.models.mail_postal_address_set_request import MailPostalAddressSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MailPostalAddressSetRequest from a JSON string
mail_postal_address_set_request_instance = MailPostalAddressSetRequest.from_json(json)
# print the JSON string representation of the object
print(MailPostalAddressSetRequest.to_json())

# convert the object into a dict
mail_postal_address_set_request_dict = mail_postal_address_set_request_instance.to_dict()
# create an instance of MailPostalAddressSetRequest from a dict
mail_postal_address_set_request_from_dict = MailPostalAddressSetRequest.from_dict(mail_postal_address_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


