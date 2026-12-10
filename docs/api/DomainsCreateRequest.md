# DomainsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hostname** | **str** | e.g. links.example.com | 

## Example

```python
from linkyhub_api.models.domains_create_request import DomainsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DomainsCreateRequest from a JSON string
domains_create_request_instance = DomainsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(DomainsCreateRequest.to_json())

# convert the object into a dict
domains_create_request_dict = domains_create_request_instance.to_dict()
# create an instance of DomainsCreateRequest from a dict
domains_create_request_from_dict = DomainsCreateRequest.from_dict(domains_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


