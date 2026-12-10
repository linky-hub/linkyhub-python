# InvoicesUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 

## Example

```python
from linkyhub_api.models.invoices_update_request import InvoicesUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of InvoicesUpdateRequest from a JSON string
invoices_update_request_instance = InvoicesUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(InvoicesUpdateRequest.to_json())

# convert the object into a dict
invoices_update_request_dict = invoices_update_request_instance.to_dict()
# create an instance of InvoicesUpdateRequest from a dict
invoices_update_request_from_dict = InvoicesUpdateRequest.from_dict(invoices_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


