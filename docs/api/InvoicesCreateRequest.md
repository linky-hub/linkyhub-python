# InvoicesCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_name** | **str** |  | 
**client_email** | **str** |  | 
**description** | **str** |  | 
**amount_cents** | **int** |  | 
**currency** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.invoices_create_request import InvoicesCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of InvoicesCreateRequest from a JSON string
invoices_create_request_instance = InvoicesCreateRequest.from_json(json)
# print the JSON string representation of the object
print(InvoicesCreateRequest.to_json())

# convert the object into a dict
invoices_create_request_dict = invoices_create_request_instance.to_dict()
# create an instance of InvoicesCreateRequest from a dict
invoices_create_request_from_dict = InvoicesCreateRequest.from_dict(invoices_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


