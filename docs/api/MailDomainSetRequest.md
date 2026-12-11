# MailDomainSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_address** | **str** | e.g. hello@yourdomain.com | 

## Example

```python
from linkyhub_api.models.mail_domain_set_request import MailDomainSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MailDomainSetRequest from a JSON string
mail_domain_set_request_instance = MailDomainSetRequest.from_json(json)
# print the JSON string representation of the object
print(MailDomainSetRequest.to_json())

# convert the object into a dict
mail_domain_set_request_dict = mail_domain_set_request_instance.to_dict()
# create an instance of MailDomainSetRequest from a dict
mail_domain_set_request_from_dict = MailDomainSetRequest.from_dict(mail_domain_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


