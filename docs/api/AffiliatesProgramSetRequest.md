# AffiliatesProgramSetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**commission_percent** | **int** |  | 
**cookie_days** | **int** | How long a click keeps counting. | 
**requires_approval** | **bool** | Approve each affiliate yourself, rather than anyone who applies. | 
**terms** | **str** |  | [optional] 
**is_active** | **bool** |  | 

## Example

```python
from linkyhub_api.models.affiliates_program_set_request import AffiliatesProgramSetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AffiliatesProgramSetRequest from a JSON string
affiliates_program_set_request_instance = AffiliatesProgramSetRequest.from_json(json)
# print the JSON string representation of the object
print(AffiliatesProgramSetRequest.to_json())

# convert the object into a dict
affiliates_program_set_request_dict = affiliates_program_set_request_instance.to_dict()
# create an instance of AffiliatesProgramSetRequest from a dict
affiliates_program_set_request_from_dict = AffiliatesProgramSetRequest.from_dict(affiliates_program_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


