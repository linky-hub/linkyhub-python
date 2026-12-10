# InvoicesReplaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_name** | **str** |  | 
**client_email** | **str** |  | 
**client_address** | **str** |  | [optional] 
**line_items** | [**List[InvoicesReplaceRequestLineItemsInner]**](InvoicesReplaceRequestLineItemsInner.md) |  | 
**currency** | **str** |  | [optional] 
**tax_basis_points** | **int** | 20% is 2000. | [optional] 
**notes** | **str** |  | [optional] 
**due_at** | **datetime** |  | [optional] 

## Example

```python
from linkyhub_api.models.invoices_replace_request import InvoicesReplaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of InvoicesReplaceRequest from a JSON string
invoices_replace_request_instance = InvoicesReplaceRequest.from_json(json)
# print the JSON string representation of the object
print(InvoicesReplaceRequest.to_json())

# convert the object into a dict
invoices_replace_request_dict = invoices_replace_request_instance.to_dict()
# create an instance of InvoicesReplaceRequest from a dict
invoices_replace_request_from_dict = InvoicesReplaceRequest.from_dict(invoices_replace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


