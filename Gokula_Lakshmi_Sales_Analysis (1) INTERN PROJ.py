<!DOCTYPE html>

<html lang="en">
<head><meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Gokula_Lakshmi_Final</title><script src="https://cdnjs.cloudflare.com/ajax/libs/require.js/2.1.10/require.min.js"></script>
<style type="text/css">
    pre { line-height: 125%; }
td.linenos .normal { color: inherit; background-color: transparent; padding-left: 5px; padding-right: 5px; }
span.linenos { color: inherit; background-color: transparent; padding-left: 5px; padding-right: 5px; }
td.linenos .special { color: #000000; background-color: #ffffc0; padding-left: 5px; padding-right: 5px; }
span.linenos.special { color: #000000; background-color: #ffffc0; padding-left: 5px; padding-right: 5px; }
.highlight .hll { background-color: var(--jp-cell-editor-active-background) }
.highlight { background: var(--jp-cell-editor-background); color: var(--jp-mirror-editor-variable-color) }
.highlight .c { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment */
.highlight .err { color: var(--jp-mirror-editor-error-color) } /* Error */
.highlight .k { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword */
.highlight .o { color: var(--jp-mirror-editor-operator-color); font-weight: bold } /* Operator */
.highlight .p { color: var(--jp-mirror-editor-punctuation-color) } /* Punctuation */
.highlight .ch { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.Hashbang */
.highlight .cm { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.Multiline */
.highlight .cp { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.Preproc */
.highlight .cpf { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.PreprocFile */
.highlight .c1 { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.Single */
.highlight .cs { color: var(--jp-mirror-editor-comment-color); font-style: italic } /* Comment.Special */
.highlight .kc { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Constant */
.highlight .kd { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Declaration */
.highlight .kn { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Namespace */
.highlight .kp { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Pseudo */
.highlight .kr { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Reserved */
.highlight .kt { color: var(--jp-mirror-editor-keyword-color); font-weight: bold } /* Keyword.Type */
.highlight .m { color: var(--jp-mirror-editor-number-color) } /* Literal.Number */
.highlight .s { color: var(--jp-mirror-editor-string-color) } /* Literal.String */
.highlight .ow { color: var(--jp-mirror-editor-operator-color); font-weight: bold } /* Operator.Word */
.highlight .pm { color: var(--jp-mirror-editor-punctuation-color) } /* Punctuation.Marker */
.highlight .w { color: var(--jp-mirror-editor-variable-color) } /* Text.Whitespace */
.highlight .mb { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Bin */
.highlight .mf { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Float */
.highlight .mh { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Hex */
.highlight .mi { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Integer */
.highlight .mo { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Oct */
.highlight .sa { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Affix */
.highlight .sb { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Backtick */
.highlight .sc { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Char */
.highlight .dl { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Delimiter */
.highlight .sd { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Doc */
.highlight .s2 { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Double */
.highlight .se { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Escape */
.highlight .sh { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Heredoc */
.highlight .si { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Interpol */
.highlight .sx { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Other */
.highlight .sr { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Regex */
.highlight .s1 { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Single */
.highlight .ss { color: var(--jp-mirror-editor-string-color) } /* Literal.String.Symbol */
.highlight .il { color: var(--jp-mirror-editor-number-color) } /* Literal.Number.Integer.Long */
  </style>
<style type="text/css">
/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*
 * Mozilla scrollbar styling
 */

/* use standard opaque scrollbars for most nodes */
[data-jp-theme-scrollbars='true'] {
  scrollbar-color: rgb(var(--jp-scrollbar-thumb-color))
    var(--jp-scrollbar-background-color);
}

/* for code nodes, use a transparent style of scrollbar. These selectors
 * will match lower in the tree, and so will override the above */
[data-jp-theme-scrollbars='true'] .CodeMirror-hscrollbar,
[data-jp-theme-scrollbars='true'] .CodeMirror-vscrollbar {
  scrollbar-color: rgba(var(--jp-scrollbar-thumb-color), 0.5) transparent;
}

/* tiny scrollbar */

.jp-scrollbar-tiny {
  scrollbar-color: rgba(var(--jp-scrollbar-thumb-color), 0.5) transparent;
  scrollbar-width: thin;
}

/* tiny scrollbar */

.jp-scrollbar-tiny::-webkit-scrollbar,
.jp-scrollbar-tiny::-webkit-scrollbar-corner {
  background-color: transparent;
  height: 4px;
  width: 4px;
}

.jp-scrollbar-tiny::-webkit-scrollbar-thumb {
  background: rgba(var(--jp-scrollbar-thumb-color), 0.5);
}

.jp-scrollbar-tiny::-webkit-scrollbar-track:horizontal {
  border-left: 0 solid transparent;
  border-right: 0 solid transparent;
}

.jp-scrollbar-tiny::-webkit-scrollbar-track:vertical {
  border-top: 0 solid transparent;
  border-bottom: 0 solid transparent;
}

/*
 * Lumino
 */

.lm-ScrollBar[data-orientation='horizontal'] {
  min-height: 16px;
  max-height: 16px;
  min-width: 45px;
  border-top: 1px solid #a0a0a0;
}

.lm-ScrollBar[data-orientation='vertical'] {
  min-width: 16px;
  max-width: 16px;
  min-height: 45px;
  border-left: 1px solid #a0a0a0;
}

.lm-ScrollBar-button {
  background-color: #f0f0f0;
  background-position: center center;
  min-height: 15px;
  max-height: 15px;
  min-width: 15px;
  max-width: 15px;
}

.lm-ScrollBar-button:hover {
  background-color: #dadada;
}

.lm-ScrollBar-button.lm-mod-active {
  background-color: #cdcdcd;
}

.lm-ScrollBar-track {
  background: #f0f0f0;
}

.lm-ScrollBar-thumb {
  background: #cdcdcd;
}

.lm-ScrollBar-thumb:hover {
  background: #bababa;
}

.lm-ScrollBar-thumb.lm-mod-active {
  background: #a0a0a0;
}

.lm-ScrollBar[data-orientation='horizontal'] .lm-ScrollBar-thumb {
  height: 100%;
  min-width: 15px;
  border-left: 1px solid #a0a0a0;
  border-right: 1px solid #a0a0a0;
}

.lm-ScrollBar[data-orientation='vertical'] .lm-ScrollBar-thumb {
  width: 100%;
  min-height: 15px;
  border-top: 1px solid #a0a0a0;
  border-bottom: 1px solid #a0a0a0;
}

.lm-ScrollBar[data-orientation='horizontal']
  .lm-ScrollBar-button[data-action='decrement'] {
  background-image: var(--jp-icon-caret-left);
  background-size: 17px;
}

.lm-ScrollBar[data-orientation='horizontal']
  .lm-ScrollBar-button[data-action='increment'] {
  background-image: var(--jp-icon-caret-right);
  background-size: 17px;
}

.lm-ScrollBar[data-orientation='vertical']
  .lm-ScrollBar-button[data-action='decrement'] {
  background-image: var(--jp-icon-caret-up);
  background-size: 17px;
}

.lm-ScrollBar[data-orientation='vertical']
  .lm-ScrollBar-button[data-action='increment'] {
  background-image: var(--jp-icon-caret-down);
  background-size: 17px;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-Widget {
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
}

.lm-Widget.lm-mod-hidden {
  display: none !important;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.lm-AccordionPanel[data-orientation='horizontal'] > .lm-AccordionPanel-title {
  /* Title is rotated for horizontal accordion panel using CSS */
  display: block;
  transform-origin: top left;
  transform: rotate(-90deg) translate(-100%);
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-CommandPalette {
  display: flex;
  flex-direction: column;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.lm-CommandPalette-search {
  flex: 0 0 auto;
}

.lm-CommandPalette-content {
  flex: 1 1 auto;
  margin: 0;
  padding: 0;
  min-height: 0;
  overflow: auto;
  list-style-type: none;
}

.lm-CommandPalette-header {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.lm-CommandPalette-item {
  display: flex;
  flex-direction: row;
}

.lm-CommandPalette-itemIcon {
  flex: 0 0 auto;
}

.lm-CommandPalette-itemContent {
  flex: 1 1 auto;
  overflow: hidden;
}

.lm-CommandPalette-itemShortcut {
  flex: 0 0 auto;
}

.lm-CommandPalette-itemLabel {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.lm-close-icon {
  border: 1px solid transparent;
  background-color: transparent;
  position: absolute;
  z-index: 1;
  right: 3%;
  top: 0;
  bottom: 0;
  margin: auto;
  padding: 7px 0;
  display: none;
  vertical-align: middle;
  outline: 0;
  cursor: pointer;
}
.lm-close-icon:after {
  content: 'X';
  display: block;
  width: 15px;
  height: 15px;
  text-align: center;
  color: #000;
  font-weight: normal;
  font-size: 12px;
  cursor: pointer;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-DockPanel {
  z-index: 0;
}

.lm-DockPanel-widget {
  z-index: 0;
}

.lm-DockPanel-tabBar {
  z-index: 1;
}

.lm-DockPanel-handle {
  z-index: 2;
}

.lm-DockPanel-handle.lm-mod-hidden {
  display: none !important;
}

.lm-DockPanel-handle:after {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  content: '';
}

.lm-DockPanel-handle[data-orientation='horizontal'] {
  cursor: ew-resize;
}

.lm-DockPanel-handle[data-orientation='vertical'] {
  cursor: ns-resize;
}

.lm-DockPanel-handle[data-orientation='horizontal']:after {
  left: 50%;
  min-width: 8px;
  transform: translateX(-50%);
}

.lm-DockPanel-handle[data-orientation='vertical']:after {
  top: 50%;
  min-height: 8px;
  transform: translateY(-50%);
}

.lm-DockPanel-overlay {
  z-index: 3;
  box-sizing: border-box;
  pointer-events: none;
}

.lm-DockPanel-overlay.lm-mod-hidden {
  display: none !important;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-Menu {
  z-index: 10000;
  position: absolute;
  white-space: nowrap;
  overflow-x: hidden;
  overflow-y: auto;
  outline: none;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.lm-Menu-content {
  margin: 0;
  padding: 0;
  display: table;
  list-style-type: none;
}

.lm-Menu-item {
  display: table-row;
}

.lm-Menu-item.lm-mod-hidden,
.lm-Menu-item.lm-mod-collapsed {
  display: none !important;
}

.lm-Menu-itemIcon,
.lm-Menu-itemSubmenuIcon {
  display: table-cell;
  text-align: center;
}

.lm-Menu-itemLabel {
  display: table-cell;
  text-align: left;
}

.lm-Menu-itemShortcut {
  display: table-cell;
  text-align: right;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-MenuBar {
  outline: none;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.lm-MenuBar-content {
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: row;
  list-style-type: none;
}

.lm-MenuBar-item {
  box-sizing: border-box;
}

.lm-MenuBar-itemIcon,
.lm-MenuBar-itemLabel {
  display: inline-block;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-ScrollBar {
  display: flex;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.lm-ScrollBar[data-orientation='horizontal'] {
  flex-direction: row;
}

.lm-ScrollBar[data-orientation='vertical'] {
  flex-direction: column;
}

.lm-ScrollBar-button {
  box-sizing: border-box;
  flex: 0 0 auto;
}

.lm-ScrollBar-track {
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
  flex: 1 1 auto;
}

.lm-ScrollBar-thumb {
  box-sizing: border-box;
  position: absolute;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-SplitPanel-child {
  z-index: 0;
}

.lm-SplitPanel-handle {
  z-index: 1;
}

.lm-SplitPanel-handle.lm-mod-hidden {
  display: none !important;
}

.lm-SplitPanel-handle:after {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  content: '';
}

.lm-SplitPanel[data-orientation='horizontal'] > .lm-SplitPanel-handle {
  cursor: ew-resize;
}

.lm-SplitPanel[data-orientation='vertical'] > .lm-SplitPanel-handle {
  cursor: ns-resize;
}

.lm-SplitPanel[data-orientation='horizontal'] > .lm-SplitPanel-handle:after {
  left: 50%;
  min-width: 8px;
  transform: translateX(-50%);
}

.lm-SplitPanel[data-orientation='vertical'] > .lm-SplitPanel-handle:after {
  top: 50%;
  min-height: 8px;
  transform: translateY(-50%);
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-TabBar {
  display: flex;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.lm-TabBar[data-orientation='horizontal'] {
  flex-direction: row;
  align-items: flex-end;
}

.lm-TabBar[data-orientation='vertical'] {
  flex-direction: column;
  align-items: flex-end;
}

.lm-TabBar-content {
  margin: 0;
  padding: 0;
  display: flex;
  flex: 1 1 auto;
  list-style-type: none;
}

.lm-TabBar[data-orientation='horizontal'] > .lm-TabBar-content {
  flex-direction: row;
}

.lm-TabBar[data-orientation='vertical'] > .lm-TabBar-content {
  flex-direction: column;
}

.lm-TabBar-tab {
  display: flex;
  flex-direction: row;
  box-sizing: border-box;
  overflow: hidden;
  touch-action: none; /* Disable native Drag/Drop */
}

.lm-TabBar-tabIcon,
.lm-TabBar-tabCloseIcon {
  flex: 0 0 auto;
}

.lm-TabBar-tabLabel {
  flex: 1 1 auto;
  overflow: hidden;
  white-space: nowrap;
}

.lm-TabBar-tabInput {
  user-select: all;
  width: 100%;
  box-sizing: border-box;
}

.lm-TabBar-tab.lm-mod-hidden {
  display: none !important;
}

.lm-TabBar-addButton.lm-mod-hidden {
  display: none !important;
}

.lm-TabBar.lm-mod-dragging .lm-TabBar-tab {
  position: relative;
}

.lm-TabBar.lm-mod-dragging[data-orientation='horizontal'] .lm-TabBar-tab {
  left: 0;
  transition: left 150ms ease;
}

.lm-TabBar.lm-mod-dragging[data-orientation='vertical'] .lm-TabBar-tab {
  top: 0;
  transition: top 150ms ease;
}

.lm-TabBar.lm-mod-dragging .lm-TabBar-tab.lm-mod-dragging {
  transition: none;
}

.lm-TabBar-tabLabel .lm-TabBar-tabInput {
  user-select: all;
  width: 100%;
  box-sizing: border-box;
  background: inherit;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-TabPanel-tabBar {
  z-index: 1;
}

.lm-TabPanel-stackedPanel {
  z-index: 0;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-Collapse {
  display: flex;
  flex-direction: column;
  align-items: stretch;
}

.jp-Collapse-header {
  padding: 1px 12px;
  background-color: var(--jp-layout-color1);
  border-bottom: solid var(--jp-border-width) var(--jp-border-color2);
  color: var(--jp-ui-font-color1);
  cursor: pointer;
  display: flex;
  align-items: center;
  font-size: var(--jp-ui-font-size0);
  font-weight: 600;
  text-transform: uppercase;
  user-select: none;
}

.jp-Collapser-icon {
  height: 16px;
}

.jp-Collapse-header-collapsed .jp-Collapser-icon {
  transform: rotate(-90deg);
  margin: auto 0;
}

.jp-Collapser-title {
  line-height: 25px;
}

.jp-Collapse-contents {
  padding: 0 12px;
  background-color: var(--jp-layout-color1);
  color: var(--jp-ui-font-color1);
  overflow: auto;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/* This file was auto-generated by ensureUiComponents() in @jupyterlab/buildutils */

/**
 * (DEPRECATED) Support for consuming icons as CSS background images
 */

/* Icons urls */

:root {
  --jp-icon-add-above: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTQiIGhlaWdodD0iMTQiIHZpZXdCb3g9IjAgMCAxNCAxNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgY2xpcC1wYXRoPSJ1cmwoI2NsaXAwXzEzN18xOTQ5MikiPgo8cGF0aCBjbGFzcz0ianAtaWNvbjMiIGQ9Ik00Ljc1IDQuOTMwNjZINi42MjVWNi44MDU2NkM2LjYyNSA3LjAxMTkxIDYuNzkzNzUgNy4xODA2NiA3IDcuMTgwNjZDNy4yMDYyNSA3LjE4MDY2IDcuMzc1IDcuMDExOTEgNy4zNzUgNi44MDU2NlY0LjkzMDY2SDkuMjVDOS40NTYyNSA0LjkzMDY2IDkuNjI1IDQuNzYxOTEgOS42MjUgNC41NTU2NkM5LjYyNSA0LjM0OTQxIDkuNDU2MjUgNC4xODA2NiA5LjI1IDQuMTgwNjZINy4zNzVWMi4zMDU2NkM3LjM3NSAyLjA5OTQxIDcuMjA2MjUgMS45MzA2NiA3IDEuOTMwNjZDNi43OTM3NSAxLjkzMDY2IDYuNjI1IDIuMDk5NDEgNi42MjUgMi4zMDU2NlY0LjE4MDY2SDQuNzVDNC41NDM3NSA0LjE4MDY2IDQuMzc1IDQuMzQ5NDEgNC4zNzUgNC41NTU2NkM0LjM3NSA0Ljc2MTkxIDQuNTQzNzUgNC45MzA2NiA0Ljc1IDQuOTMwNjZaIiBmaWxsPSIjNjE2MTYxIiBzdHJva2U9IiM2MTYxNjEiIHN0cm9rZS13aWR0aD0iMC43Ii8+CjwvZz4KPHBhdGggY2xhc3M9ImpwLWljb24zIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGNsaXAtcnVsZT0iZXZlbm9kZCIgZD0iTTExLjUgOS41VjExLjVMMi41IDExLjVWOS41TDExLjUgOS41Wk0xMiA4QzEyLjU1MjMgOCAxMyA4LjQ0NzcyIDEzIDlWMTJDMTMgMTIuNTUyMyAxMi41NTIzIDEzIDEyIDEzTDIgMTNDMS40NDc3MiAxMyAxIDEyLjU1MjMgMSAxMlY5QzEgOC40NDc3MiAxLjQ0NzcxIDggMiA4TDEyIDhaIiBmaWxsPSIjNjE2MTYxIi8+CjxkZWZzPgo8Y2xpcFBhdGggaWQ9ImNsaXAwXzEzN18xOTQ5MiI+CjxyZWN0IGNsYXNzPSJqcC1pY29uMyIgd2lkdGg9IjYiIGhlaWdodD0iNiIgZmlsbD0id2hpdGUiIHRyYW5zZm9ybT0ibWF0cml4KC0xIDAgMCAxIDEwIDEuNTU1NjYpIi8+CjwvY2xpcFBhdGg+CjwvZGVmcz4KPC9zdmc+Cg==);
  --jp-icon-add-below: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTQiIGhlaWdodD0iMTQiIHZpZXdCb3g9IjAgMCAxNCAxNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGcgY2xpcC1wYXRoPSJ1cmwoI2NsaXAwXzEzN18xOTQ5OCkiPgo8cGF0aCBjbGFzcz0ianAtaWNvbjMiIGQ9Ik05LjI1IDEwLjA2OTNMNy4zNzUgMTAuMDY5M0w3LjM3NSA4LjE5NDM0QzcuMzc1IDcuOTg4MDkgNy4yMDYyNSA3LjgxOTM0IDcgNy44MTkzNEM2Ljc5Mzc1IDcuODE5MzQgNi42MjUgNy45ODgwOSA2LjYyNSA4LjE5NDM0TDYuNjI1IDEwLjA2OTNMNC43NSAxMC4wNjkzQzQuNTQzNzUgMTAuMDY5MyA0LjM3NSAxMC4yMzgxIDQuMzc1IDEwLjQ0NDNDNC4zNzUgMTAuNjUwNiA0LjU0Mzc1IDEwLjgxOTMgNC43NSAxMC44MTkzTDYuNjI1IDEwLjgxOTNMNi42MjUgMTIuNjk0M0M2LjYyNSAxMi45MDA2IDYuNzkzNzUgMTMuMDY5MyA3IDEzLjA2OTNDNy4yMDYyNSAxMy4wNjkzIDcuMzc1IDEyLjkwMDYgNy4zNzUgMTIuNjk0M0w3LjM3NSAxMC44MTkzTDkuMjUgMTAuODE5M0M5LjQ1NjI1IDEwLjgxOTMgOS42MjUgMTAuNjUwNiA5LjYyNSAxMC40NDQzQzkuNjI1IDEwLjIzODEgOS40NTYyNSAxMC4wNjkzIDkuMjUgMTAuMDY5M1oiIGZpbGw9IiM2MTYxNjEiIHN0cm9rZT0iIzYxNjE2MSIgc3Ryb2tlLXdpZHRoPSIwLjciLz4KPC9nPgo8cGF0aCBjbGFzcz0ianAtaWNvbjMiIGZpbGwtcnVsZT0iZXZlbm9kZCIgY2xpcC1ydWxlPSJldmVub2RkIiBkPSJNMi41IDUuNUwyLjUgMy41TDExLjUgMy41TDExLjUgNS41TDIuNSA1LjVaTTIgN0MxLjQ0NzcyIDcgMSA2LjU1MjI4IDEgNkwxIDNDMSAyLjQ0NzcyIDEuNDQ3NzIgMiAyIDJMMTIgMkMxMi41NTIzIDIgMTMgMi40NDc3MiAxMyAzTDEzIDZDMTMgNi41NTIyOSAxMi41NTIzIDcgMTIgN0wyIDdaIiBmaWxsPSIjNjE2MTYxIi8+CjxkZWZzPgo8Y2xpcFBhdGggaWQ9ImNsaXAwXzEzN18xOTQ5OCI+CjxyZWN0IGNsYXNzPSJqcC1pY29uMyIgd2lkdGg9IjYiIGhlaWdodD0iNiIgZmlsbD0id2hpdGUiIHRyYW5zZm9ybT0ibWF0cml4KDEgMS43NDg0NmUtMDcgMS43NDg0NmUtMDcgLTEgNCAxMy40NDQzKSIvPgo8L2NsaXBQYXRoPgo8L2RlZnM+Cjwvc3ZnPgo=);
  --jp-icon-add: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTE5IDEzaC02djZoLTJ2LTZINXYtMmg2VjVoMnY2aDZ2MnoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-bell: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE2IDE2IiB2ZXJzaW9uPSIxLjEiPgogICA8cGF0aCBjbGFzcz0ianAtaWNvbjIganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjMzMzMzMzIgogICAgICBkPSJtOCAwLjI5Yy0xLjQgMC0yLjcgMC43My0zLjYgMS44LTEuMiAxLjUtMS40IDMuNC0xLjUgNS4yLTAuMTggMi4yLTAuNDQgNC0yLjMgNS4zbDAuMjggMS4zaDVjMC4wMjYgMC42NiAwLjMyIDEuMSAwLjcxIDEuNSAwLjg0IDAuNjEgMiAwLjYxIDIuOCAwIDAuNTItMC40IDAuNi0xIDAuNzEtMS41aDVsMC4yOC0xLjNjLTEuOS0wLjk3LTIuMi0zLjMtMi4zLTUuMy0wLjEzLTEuOC0wLjI2LTMuNy0xLjUtNS4yLTAuODUtMS0yLjItMS44LTMuNi0xLjh6bTAgMS40YzAuODggMCAxLjkgMC41NSAyLjUgMS4zIDAuODggMS4xIDEuMSAyLjcgMS4yIDQuNCAwLjEzIDEuNyAwLjIzIDMuNiAxLjMgNS4yaC0xMGMxLjEtMS42IDEuMi0zLjQgMS4zLTUuMiAwLjEzLTEuNyAwLjMtMy4zIDEuMi00LjQgMC41OS0wLjcyIDEuNi0xLjMgMi41LTEuM3ptLTAuNzQgMTJoMS41Yy0wLjAwMTUgMC4yOCAwLjAxNSAwLjc5LTAuNzQgMC43OS0wLjczIDAuMDAxNi0wLjcyLTAuNTMtMC43NC0wLjc5eiIgLz4KPC9zdmc+Cg==);
  --jp-icon-bug-dot: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiM2MTYxNjEiPgogICAgICAgIDxwYXRoIGZpbGwtcnVsZT0iZXZlbm9kZCIgY2xpcC1ydWxlPSJldmVub2RkIiBkPSJNMTcuMTkgOEgyMFYxMEgxNy45MUMxNy45NiAxMC4zMyAxOCAxMC42NiAxOCAxMVYxMkgyMFYxNEgxOC41SDE4VjE0LjAyNzVDMTUuNzUgMTQuMjc2MiAxNCAxNi4xODM3IDE0IDE4LjVDMTQgMTkuMjA4IDE0LjE2MzUgMTkuODc3OSAxNC40NTQ5IDIwLjQ3MzlDMTMuNzA2MyAyMC44MTE3IDEyLjg3NTcgMjEgMTIgMjFDOS43OCAyMSA3Ljg1IDE5Ljc5IDYuODEgMThINFYxNkg2LjA5QzYuMDQgMTUuNjcgNiAxNS4zNCA2IDE1VjE0SDRWMTJINlYxMUM2IDEwLjY2IDYuMDQgMTAuMzMgNi4wOSAxMEg0VjhINi44MUM3LjI2IDcuMjIgNy44OCA2LjU1IDguNjIgNi4wNEw3IDQuNDFMOC40MSAzTDEwLjU5IDUuMTdDMTEuMDQgNS4wNiAxMS41MSA1IDEyIDVDMTIuNDkgNSAxMi45NiA1LjA2IDEzLjQyIDUuMTdMMTUuNTkgM0wxNyA0LjQxTDE1LjM3IDYuMDRDMTYuMTIgNi41NSAxNi43NCA3LjIyIDE3LjE5IDhaTTEwIDE2SDE0VjE0SDEwVjE2Wk0xMCAxMkgxNFYxMEgxMFYxMloiIGZpbGw9IiM2MTYxNjEiLz4KICAgICAgICA8cGF0aCBkPSJNMjIgMTguNUMyMiAyMC40MzMgMjAuNDMzIDIyIDE4LjUgMjJDMTYuNTY3IDIyIDE1IDIwLjQzMyAxNSAxOC41QzE1IDE2LjU2NyAxNi41NjcgMTUgMTguNSAxNUMyMC40MzMgMTUgMjIgMTYuNTY3IDIyIDE4LjVaIiBmaWxsPSIjNjE2MTYxIi8+CiAgICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-bug: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxwYXRoIGQ9Ik0yMCA4aC0yLjgxYy0uNDUtLjc4LTEuMDctMS40NS0xLjgyLTEuOTZMMTcgNC40MSAxNS41OSAzbC0yLjE3IDIuMTdDMTIuOTYgNS4wNiAxMi40OSA1IDEyIDVjLS40OSAwLS45Ni4wNi0xLjQxLjE3TDguNDEgMyA3IDQuNDFsMS42MiAxLjYzQzcuODggNi41NSA3LjI2IDcuMjIgNi44MSA4SDR2MmgyLjA5Yy0uMDUuMzMtLjA5LjY2LS4wOSAxdjFINHYyaDJ2MWMwIC4zNC4wNC42Ny4wOSAxSDR2MmgyLjgxYzEuMDQgMS43OSAyLjk3IDMgNS4xOSAzczQuMTUtMS4yMSA1LjE5LTNIMjB2LTJoLTIuMDljLjA1LS4zMy4wOS0uNjYuMDktMXYtMWgydi0yaC0ydi0xYzAtLjM0LS4wNC0uNjctLjA5LTFIMjBWOHptLTYgOGgtNHYtMmg0djJ6bTAtNGgtNHYtMmg0djJ6Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-build: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTE0LjkgMTcuNDVDMTYuMjUgMTcuNDUgMTcuMzUgMTYuMzUgMTcuMzUgMTVDMTcuMzUgMTMuNjUgMTYuMjUgMTIuNTUgMTQuOSAxMi41NUMxMy41NCAxMi41NSAxMi40NSAxMy42NSAxMi40NSAxNUMxMi40NSAxNi4zNSAxMy41NCAxNy40NSAxNC45IDE3LjQ1Wk0yMC4xIDE1LjY4TDIxLjU4IDE2Ljg0QzIxLjcxIDE2Ljk1IDIxLjc1IDE3LjEzIDIxLjY2IDE3LjI5TDIwLjI2IDE5LjcxQzIwLjE3IDE5Ljg2IDIwIDE5LjkyIDE5LjgzIDE5Ljg2TDE4LjA5IDE5LjE2QzE3LjczIDE5LjQ0IDE3LjMzIDE5LjY3IDE2LjkxIDE5Ljg1TDE2LjY0IDIxLjdDMTYuNjIgMjEuODcgMTYuNDcgMjIgMTYuMyAyMkgxMy41QzEzLjMyIDIyIDEzLjE4IDIxLjg3IDEzLjE1IDIxLjdMMTIuODkgMTkuODVDMTIuNDYgMTkuNjcgMTIuMDcgMTkuNDQgMTEuNzEgMTkuMTZMOS45NjAwMiAxOS44NkM5LjgxMDAyIDE5LjkyIDkuNjIwMDIgMTkuODYgOS41NDAwMiAxOS43MUw4LjE0MDAyIDE3LjI5QzguMDUwMDIgMTcuMTMgOC4wOTAwMiAxNi45NSA4LjIyMDAyIDE2Ljg0TDkuNzAwMDIgMTUuNjhMOS42NTAwMSAxNUw5LjcwMDAyIDE0LjMxTDguMjIwMDIgMTMuMTZDOC4wOTAwMiAxMy4wNSA4LjA1MDAyIDEyLjg2IDguMTQwMDIgMTIuNzFMOS41NDAwMiAxMC4yOUM5LjYyMDAyIDEwLjEzIDkuODEwMDIgMTAuMDcgOS45NjAwMiAxMC4xM0wxMS43MSAxMC44NEMxMi4wNyAxMC41NiAxMi40NiAxMC4zMiAxMi44OSAxMC4xNUwxMy4xNSA4LjI4OTk4QzEzLjE4IDguMTI5OTggMTMuMzIgNy45OTk5OCAxMy41IDcuOTk5OThIMTYuM0MxNi40NyA3Ljk5OTk4IDE2LjYyIDguMTI5OTggMTYuNjQgOC4yODk5OEwxNi45MSAxMC4xNUMxNy4zMyAxMC4zMiAxNy43MyAxMC41NiAxOC4wOSAxMC44NEwxOS44MyAxMC4xM0MyMCAxMC4wNyAyMC4xNyAxMC4xMyAyMC4yNiAxMC4yOUwyMS42NiAxMi43MUMyMS43NSAxMi44NiAyMS43MSAxMy4wNSAyMS41OCAxMy4xNkwyMC4xIDE0LjMxTDIwLjE1IDE1TDIwLjEgMTUuNjhaIi8+CiAgICA8cGF0aCBkPSJNNy4zMjk2NiA3LjQ0NDU0QzguMDgzMSA3LjAwOTU0IDguMzM5MzIgNi4wNTMzMiA3LjkwNDMyIDUuMjk5ODhDNy40NjkzMiA0LjU0NjQzIDYuNTA4MSA0LjI4MTU2IDUuNzU0NjYgNC43MTY1NkM1LjM5MTc2IDQuOTI2MDggNS4xMjY5NSA1LjI3MTE4IDUuMDE4NDkgNS42NzU5NEM0LjkxMDA0IDYuMDgwNzEgNC45NjY4MiA2LjUxMTk4IDUuMTc2MzQgNi44NzQ4OEM1LjYxMTM0IDcuNjI4MzIgNi41NzYyMiA3Ljg3OTU0IDcuMzI5NjYgNy40NDQ1NFpNOS42NTcxOCA0Ljc5NTkzTDEwLjg2NzIgNC45NTE3OUMxMC45NjI4IDQuOTc3NDEgMTEuMDQwMiA1LjA3MTMzIDExLjAzODIgNS4xODc5M0wxMS4wMzg4IDYuOTg4OTNDMTEuMDQ1NSA3LjEwMDU0IDEwLjk2MTYgNy4xOTUxOCAxMC44NTUgNy4yMTA1NEw5LjY2MDAxIDcuMzgwODNMOS4yMzkxNSA4LjEzMTg4TDkuNjY5NjEgOS4yNTc0NUM5LjcwNzI5IDkuMzYyNzEgOS42NjkzNCA5LjQ3Njk5IDkuNTc0MDggOS41MzE5OUw4LjAxNTIzIDEwLjQzMkM3LjkxMTMxIDEwLjQ5MiA3Ljc5MzM3IDEwLjQ2NzcgNy43MjEwNSAxMC4zODI0TDYuOTg3NDggOS40MzE4OEw2LjEwOTMxIDkuNDMwODNMNS4zNDcwNCAxMC4zOTA1QzUuMjg5MDkgMTAuNDcwMiA1LjE3MzgzIDEwLjQ5MDUgNS4wNzE4NyAxMC40MzM5TDMuNTEyNDUgOS41MzI5M0MzLjQxMDQ5IDkuNDc2MzMgMy4zNzY0NyA5LjM1NzQxIDMuNDEwNzUgOS4yNTY3OUwzLjg2MzQ3IDguMTQwOTNMMy42MTc0OSA3Ljc3NDg4TDMuNDIzNDcgNy4zNzg4M0wyLjIzMDc1IDcuMjEyOTdDMi4xMjY0NyA3LjE5MjM1IDIuMDQwNDkgNy4xMDM0MiAyLjA0MjQ1IDYuOTg2ODJMMi4wNDE4NyA1LjE4NTgyQzIuMDQzODMgNS4wNjkyMiAyLjExOTA5IDQuOTc5NTggMi4yMTcwNCA0Ljk2OTIyTDMuNDIwNjUgNC43OTM5M0wzLjg2NzQ5IDQuMDI3ODhMMy40MTEwNSAyLjkxNzMxQzMuMzczMzcgMi44MTIwNCAzLjQxMTMxIDIuNjk3NzYgMy41MTUyMyAyLjYzNzc2TDUuMDc0MDggMS43Mzc3NkM1LjE2OTM0IDEuNjgyNzYgNS4yODcyOSAxLjcwNzA0IDUuMzU5NjEgMS43OTIzMUw2LjExOTE1IDIuNzI3ODhMNi45ODAwMSAyLjczODkzTDcuNzI0OTYgMS43ODkyMkM3Ljc5MTU2IDEuNzA0NTggNy45MTU0OCAxLjY3OTIyIDguMDA4NzkgMS43NDA4Mkw5LjU2ODIxIDIuNjQxODJDOS42NzAxNyAyLjY5ODQyIDkuNzEyODUgMi44MTIzNCA5LjY4NzIzIDIuOTA3OTdMOS4yMTcxOCA0LjAzMzgzTDkuNDYzMTYgNC4zOTk4OEw5LjY1NzE4IDQuNzk1OTNaIi8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-caret-down-empty-thin: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwIDIwIj4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSIgc2hhcGUtcmVuZGVyaW5nPSJnZW9tZXRyaWNQcmVjaXNpb24iPgoJCTxwb2x5Z29uIGNsYXNzPSJzdDEiIHBvaW50cz0iOS45LDEzLjYgMy42LDcuNCA0LjQsNi42IDkuOSwxMi4yIDE1LjQsNi43IDE2LjEsNy40ICIvPgoJPC9nPgo8L3N2Zz4K);
  --jp-icon-caret-down-empty: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiIHNoYXBlLXJlbmRlcmluZz0iZ2VvbWV0cmljUHJlY2lzaW9uIj4KICAgIDxwYXRoIGQ9Ik01LjIsNS45TDksOS43bDMuOC0zLjhsMS4yLDEuMmwtNC45LDVsLTQuOS01TDUuMiw1Ljl6Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-caret-down: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiIHNoYXBlLXJlbmRlcmluZz0iZ2VvbWV0cmljUHJlY2lzaW9uIj4KICAgIDxwYXRoIGQ9Ik01LjIsNy41TDksMTEuMmwzLjgtMy44SDUuMnoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-caret-left: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSIgc2hhcGUtcmVuZGVyaW5nPSJnZW9tZXRyaWNQcmVjaXNpb24iPgoJCTxwYXRoIGQ9Ik0xMC44LDEyLjhMNy4xLDlsMy44LTMuOGwwLDcuNkgxMC44eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-caret-right: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiIHNoYXBlLXJlbmRlcmluZz0iZ2VvbWV0cmljUHJlY2lzaW9uIj4KICAgIDxwYXRoIGQ9Ik03LjIsNS4yTDEwLjksOWwtMy44LDMuOFY1LjJINy4yeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-caret-up-empty-thin: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwIDIwIj4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSIgc2hhcGUtcmVuZGVyaW5nPSJnZW9tZXRyaWNQcmVjaXNpb24iPgoJCTxwb2x5Z29uIGNsYXNzPSJzdDEiIHBvaW50cz0iMTUuNCwxMy4zIDkuOSw3LjcgNC40LDEzLjIgMy42LDEyLjUgOS45LDYuMyAxNi4xLDEyLjYgIi8+Cgk8L2c+Cjwvc3ZnPgo=);
  --jp-icon-caret-up: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSIgc2hhcGUtcmVuZGVyaW5nPSJnZW9tZXRyaWNQcmVjaXNpb24iPgoJCTxwYXRoIGQ9Ik01LjIsMTAuNUw5LDYuOGwzLjgsMy44SDUuMnoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-case-sensitive: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwIDIwIj4KICA8ZyBjbGFzcz0ianAtaWNvbjIiIGZpbGw9IiM0MTQxNDEiPgogICAgPHJlY3QgeD0iMiIgeT0iMiIgd2lkdGg9IjE2IiBoZWlnaHQ9IjE2Ii8+CiAgPC9nPgogIDxnIGNsYXNzPSJqcC1pY29uLWFjY2VudDIiIGZpbGw9IiNGRkYiPgogICAgPHBhdGggZD0iTTcuNiw4aDAuOWwzLjUsOGgtMS4xTDEwLDE0SDZsLTAuOSwySDRMNy42LDh6IE04LDkuMUw2LjQsMTNoMy4yTDgsOS4xeiIvPgogICAgPHBhdGggZD0iTTE2LjYsOS44Yy0wLjIsMC4xLTAuNCwwLjEtMC43LDAuMWMtMC4yLDAtMC40LTAuMS0wLjYtMC4yYy0wLjEtMC4xLTAuMi0wLjQtMC4yLTAuNyBjLTAuMywwLjMtMC42LDAuNS0wLjksMC43Yy0wLjMsMC4xLTAuNywwLjItMS4xLDAuMmMtMC4zLDAtMC41LDAtMC43LTAuMWMtMC4yLTAuMS0wLjQtMC4yLTAuNi0wLjNjLTAuMi0wLjEtMC4zLTAuMy0wLjQtMC41IGMtMC4xLTAuMi0wLjEtMC40LTAuMS0wLjdjMC0wLjMsMC4xLTAuNiwwLjItMC44YzAuMS0wLjIsMC4zLTAuNCwwLjQtMC41QzEyLDcsMTIuMiw2LjksMTIuNSw2LjhjMC4yLTAuMSwwLjUtMC4xLDAuNy0wLjIgYzAuMy0wLjEsMC41LTAuMSwwLjctMC4xYzAuMiwwLDAuNC0wLjEsMC42LTAuMWMwLjIsMCwwLjMtMC4xLDAuNC0wLjJjMC4xLTAuMSwwLjItMC4yLDAuMi0wLjRjMC0xLTEuMS0xLTEuMy0xIGMtMC40LDAtMS40LDAtMS40LDEuMmgtMC45YzAtMC40LDAuMS0wLjcsMC4yLTFjMC4xLTAuMiwwLjMtMC40LDAuNS0wLjZjMC4yLTAuMiwwLjUtMC4zLDAuOC0wLjNDMTMuMyw0LDEzLjYsNCwxMy45LDQgYzAuMywwLDAuNSwwLDAuOCwwLjFjMC4zLDAsMC41LDAuMSwwLjcsMC4yYzAuMiwwLjEsMC40LDAuMywwLjUsMC41QzE2LDUsMTYsNS4yLDE2LDUuNnYyLjljMCwwLjIsMCwwLjQsMCwwLjUgYzAsMC4xLDAuMSwwLjIsMC4zLDAuMmMwLjEsMCwwLjIsMCwwLjMsMFY5Ljh6IE0xNS4yLDYuOWMtMS4yLDAuNi0zLjEsMC4yLTMuMSwxLjRjMCwxLjQsMy4xLDEsMy4xLTAuNVY2Ljl6Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-check: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxwYXRoIGQ9Ik05IDE2LjE3TDQuODMgMTJsLTEuNDIgMS40MUw5IDE5IDIxIDdsLTEuNDEtMS40MXoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-circle-empty: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTEyIDJDNi40NyAyIDIgNi40NyAyIDEyczQuNDcgMTAgMTAgMTAgMTAtNC40NyAxMC0xMFMxNy41MyAyIDEyIDJ6bTAgMThjLTQuNDEgMC04LTMuNTktOC04czMuNTktOCA4LTggOCAzLjU5IDggOC0zLjU5IDgtOCA4eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-circle: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMTggMTgiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPGNpcmNsZSBjeD0iOSIgY3k9IjkiIHI9IjgiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-clear: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8bWFzayBpZD0iZG9udXRIb2xlIj4KICAgIDxyZWN0IHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgZmlsbD0id2hpdGUiIC8+CiAgICA8Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSI4IiBmaWxsPSJibGFjayIvPgogIDwvbWFzaz4KCiAgPGcgY2xhc3M9ImpwLWljb24zIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxyZWN0IGhlaWdodD0iMTgiIHdpZHRoPSIyIiB4PSIxMSIgeT0iMyIgdHJhbnNmb3JtPSJyb3RhdGUoMzE1LCAxMiwgMTIpIi8+CiAgICA8Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIgbWFzaz0idXJsKCNkb251dEhvbGUpIi8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-close: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbi1ub25lIGpwLWljb24tc2VsZWN0YWJsZS1pbnZlcnNlIGpwLWljb24zLWhvdmVyIiBmaWxsPSJub25lIj4KICAgIDxjaXJjbGUgY3g9IjEyIiBjeT0iMTIiIHI9IjExIi8+CiAgPC9nPgoKICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIGpwLWljb24tYWNjZW50Mi1ob3ZlciIgZmlsbD0iIzYxNjE2MSI+CiAgICA8cGF0aCBkPSJNMTkgNi40MUwxNy41OSA1IDEyIDEwLjU5IDYuNDEgNSA1IDYuNDEgMTAuNTkgMTIgNSAxNy41OSA2LjQxIDE5IDEyIDEzLjQxIDE3LjU5IDE5IDE5IDE3LjU5IDEzLjQxIDEyeiIvPgogIDwvZz4KCiAgPGcgY2xhc3M9ImpwLWljb24tbm9uZSBqcC1pY29uLWJ1c3kiIGZpbGw9Im5vbmUiPgogICAgPGNpcmNsZSBjeD0iMTIiIGN5PSIxMiIgcj0iNyIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-code-check: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBzaGFwZS1yZW5kZXJpbmc9Imdlb21ldHJpY1ByZWNpc2lvbiI+CiAgICA8cGF0aCBkPSJNNi41OSwzLjQxTDIsOEw2LjU5LDEyLjZMOCwxMS4xOEw0LjgyLDhMOCw0LjgyTDYuNTksMy40MU0xMi40MSwzLjQxTDExLDQuODJMMTQuMTgsOEwxMSwxMS4xOEwxMi40MSwxMi42TDE3LDhMMTIuNDEsMy40MU0yMS41OSwxMS41OUwxMy41LDE5LjY4TDkuODMsMTZMOC40MiwxNy40MUwxMy41LDIyLjVMMjMsMTNMMjEuNTksMTEuNTlaIiAvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-code: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjIiIGhlaWdodD0iMjIiIHZpZXdCb3g9IjAgMCAyOCAyOCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CgkJPHBhdGggZD0iTTExLjQgMTguNkw2LjggMTRMMTEuNCA5LjRMMTAgOEw0IDE0TDEwIDIwTDExLjQgMTguNlpNMTYuNiAxOC42TDIxLjIgMTRMMTYuNiA5LjRMMTggOEwyNCAxNEwxOCAyMEwxNi42IDE4LjZWMTguNloiLz4KCTwvZz4KPC9zdmc+Cg==);
  --jp-icon-collapse-all: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGgKICAgICAgICAgICAgZD0iTTggMmMxIDAgMTEgMCAxMiAwczIgMSAyIDJjMCAxIDAgMTEgMCAxMnMwIDItMiAyQzIwIDE0IDIwIDQgMjAgNFMxMCA0IDYgNGMwLTIgMS0yIDItMnoiIC8+CiAgICAgICAgPHBhdGgKICAgICAgICAgICAgZD0iTTE4IDhjMC0xLTEtMi0yLTJTNSA2IDQgNnMtMiAxLTIgMmMwIDEgMCAxMSAwIDEyczEgMiAyIDJjMSAwIDExIDAgMTIgMHMyLTEgMi0yYzAtMSAwLTExIDAtMTJ6bS0yIDB2MTJINFY4eiIgLz4KICAgICAgICA8cGF0aCBkPSJNNiAxM3YyaDh2LTJ6IiAvPgogICAgPC9nPgo8L3N2Zz4K);
  --jp-icon-console: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwMCAyMDAiPgogIDxnIGNsYXNzPSJqcC1jb25zb2xlLWljb24tYmFja2dyb3VuZC1jb2xvciBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiMwMjg4RDEiPgogICAgPHBhdGggZD0iTTIwIDE5LjhoMTYwdjE1OS45SDIweiIvPgogIDwvZz4KICA8ZyBjbGFzcz0ianAtY29uc29sZS1pY29uLWNvbG9yIGpwLWljb24tc2VsZWN0YWJsZS1pbnZlcnNlIiBmaWxsPSIjZmZmIj4KICAgIDxwYXRoIGQ9Ik0xMDUgMTI3LjNoNDB2MTIuOGgtNDB6TTUxLjEgNzdMNzQgOTkuOWwtMjMuMyAyMy4zIDEwLjUgMTAuNSAyMy4zLTIzLjNMOTUgOTkuOSA4NC41IDg5LjQgNjEuNiA2Ni41eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-copy: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMTggMTgiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTExLjksMUgzLjJDMi40LDEsMS43LDEuNywxLjcsMi41djEwLjJoMS41VjIuNWg4LjdWMXogTTE0LjEsMy45aC04Yy0wLjgsMC0xLjUsMC43LTEuNSwxLjV2MTAuMmMwLDAuOCwwLjcsMS41LDEuNSwxLjVoOCBjMC44LDAsMS41LTAuNywxLjUtMS41VjUuNEMxNS41LDQuNiwxNC45LDMuOSwxNC4xLDMuOXogTTE0LjEsMTUuNWgtOFY1LjRoOFYxNS41eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-copyright: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGVuYWJsZS1iYWNrZ3JvdW5kPSJuZXcgMCAwIDI0IDI0IiBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCI+CiAgPGcgY2xhc3M9ImpwLWljb24zIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxwYXRoIGQ9Ik0xMS44OCw5LjE0YzEuMjgsMC4wNiwxLjYxLDEuMTUsMS42MywxLjY2aDEuNzljLTAuMDgtMS45OC0xLjQ5LTMuMTktMy40NS0zLjE5QzkuNjQsNy42MSw4LDksOCwxMi4xNCBjMCwxLjk0LDAuOTMsNC4yNCwzLjg0LDQuMjRjMi4yMiwwLDMuNDEtMS42NSwzLjQ0LTIuOTVoLTEuNzljLTAuMDMsMC41OS0wLjQ1LDEuMzgtMS42MywxLjQ0QzEwLjU1LDE0LjgzLDEwLDEzLjgxLDEwLDEyLjE0IEMxMCw5LjI1LDExLjI4LDkuMTYsMTEuODgsOS4xNHogTTEyLDJDNi40OCwyLDIsNi40OCwyLDEyczQuNDgsMTAsMTAsMTBzMTAtNC40OCwxMC0xMFMxNy41MiwyLDEyLDJ6IE0xMiwyMGMtNC40MSwwLTgtMy41OS04LTggczMuNTktOCw4LThzOCwzLjU5LDgsOFMxNi40MSwyMCwxMiwyMHoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-cut: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTkuNjQgNy42NGMuMjMtLjUuMzYtMS4wNS4zNi0xLjY0IDAtMi4yMS0xLjc5LTQtNC00UzIgMy43OSAyIDZzMS43OSA0IDQgNGMuNTkgMCAxLjE0LS4xMyAxLjY0LS4zNkwxMCAxMmwtMi4zNiAyLjM2QzcuMTQgMTQuMTMgNi41OSAxNCA2IDE0Yy0yLjIxIDAtNCAxLjc5LTQgNHMxLjc5IDQgNCA0IDQtMS43OSA0LTRjMC0uNTktLjEzLTEuMTQtLjM2LTEuNjRMMTIgMTRsNyA3aDN2LTFMOS42NCA3LjY0ek02IDhjLTEuMSAwLTItLjg5LTItMnMuOS0yIDItMiAyIC44OSAyIDItLjkgMi0yIDJ6bTAgMTJjLTEuMSAwLTItLjg5LTItMnMuOS0yIDItMiAyIC44OSAyIDItLjkgMi0yIDJ6bTYtNy41Yy0uMjggMC0uNS0uMjItLjUtLjVzLjIyLS41LjUtLjUuNS4yMi41LjUtLjIyLjUtLjUuNXpNMTkgM2wtNiA2IDIgMiA3LTdWM3oiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-delete: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjE2cHgiIGhlaWdodD0iMTZweCI+CiAgICA8cGF0aCBkPSJNMCAwaDI0djI0SDB6IiBmaWxsPSJub25lIiAvPgogICAgPHBhdGggY2xhc3M9ImpwLWljb24zIiBmaWxsPSIjNjI2MjYyIiBkPSJNNiAxOWMwIDEuMS45IDIgMiAyaDhjMS4xIDAgMi0uOSAyLTJWN0g2djEyek0xOSA0aC0zLjVsLTEtMWgtNWwtMSAxSDV2MmgxNFY0eiIgLz4KPC9zdmc+Cg==);
  --jp-icon-download: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTE5IDloLTRWM0g5djZINWw3IDcgNy03ek01IDE4djJoMTR2LTJINXoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-duplicate: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTQiIGhlaWdodD0iMTQiIHZpZXdCb3g9IjAgMCAxNCAxNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggY2xhc3M9ImpwLWljb24zIiBmaWxsLXJ1bGU9ImV2ZW5vZGQiIGNsaXAtcnVsZT0iZXZlbm9kZCIgZD0iTTIuNzk5OTggMC44NzVIOC44OTU4MkM5LjIwMDYxIDAuODc1IDkuNDQ5OTggMS4xMzkxNCA5LjQ0OTk4IDEuNDYxOThDOS40NDk5OCAxLjc4NDgyIDkuMjAwNjEgMi4wNDg5NiA4Ljg5NTgyIDIuMDQ4OTZIMy4zNTQxNUMzLjA0OTM2IDIuMDQ4OTYgMi43OTk5OCAyLjMxMzEgMi43OTk5OCAyLjYzNTk0VjkuNjc5NjlDMi43OTk5OCAxMC4wMDI1IDIuNTUwNjEgMTAuMjY2NyAyLjI0NTgyIDEwLjI2NjdDMS45NDEwMyAxMC4yNjY3IDEuNjkxNjUgMTAuMDAyNSAxLjY5MTY1IDkuNjc5NjlWMi4wNDg5NkMxLjY5MTY1IDEuNDAzMjggMi4xOTA0IDAuODc1IDIuNzk5OTggMC44NzVaTTUuMzY2NjUgMTEuOVY0LjU1SDExLjA4MzNWMTEuOUg1LjM2NjY1Wk00LjE0MTY1IDQuMTQxNjdDNC4xNDE2NSAzLjY5MDYzIDQuNTA3MjggMy4zMjUgNC45NTgzMiAzLjMyNUgxMS40OTE3QzExLjk0MjcgMy4zMjUgMTIuMzA4MyAzLjY5MDYzIDEyLjMwODMgNC4xNDE2N1YxMi4zMDgzQzEyLjMwODMgMTIuNzU5NCAxMS45NDI3IDEzLjEyNSAxMS40OTE3IDEzLjEyNUg0Ljk1ODMyQzQuNTA3MjggMTMuMTI1IDQuMTQxNjUgMTIuNzU5NCA0LjE0MTY1IDEyLjMwODNWNC4xNDE2N1oiIGZpbGw9IiM2MTYxNjEiLz4KPHBhdGggY2xhc3M9ImpwLWljb24zIiBkPSJNOS40MzU3NCA4LjI2NTA3SDguMzY0MzFWOS4zMzY1QzguMzY0MzEgOS40NTQzNSA4LjI2Nzg4IDkuNTUwNzggOC4xNTAwMiA5LjU1MDc4QzguMDMyMTcgOS41NTA3OCA3LjkzNTc0IDkuNDU0MzUgNy45MzU3NCA5LjMzNjVWOC4yNjUwN0g2Ljg2NDMxQzYuNzQ2NDUgOC4yNjUwNyA2LjY1MDAyIDguMTY4NjQgNi42NTAwMiA4LjA1MDc4QzYuNjUwMDIgNy45MzI5MiA2Ljc0NjQ1IDcuODM2NSA2Ljg2NDMxIDcuODM2NUg3LjkzNTc0VjYuNzY1MDdDNy45MzU3NCA2LjY0NzIxIDguMDMyMTcgNi41NTA3OCA4LjE1MDAyIDYuNTUwNzhDOC4yNjc4OCA2LjU1MDc4IDguMzY0MzEgNi42NDcyMSA4LjM2NDMxIDYuNzY1MDdWNy44MzY1SDkuNDM1NzRDOS41NTM2IDcuODM2NSA5LjY1MDAyIDcuOTMyOTIgOS42NTAwMiA4LjA1MDc4QzkuNjUwMDIgOC4xNjg2NCA5LjU1MzYgOC4yNjUwNyA5LjQzNTc0IDguMjY1MDdaIiBmaWxsPSIjNjE2MTYxIiBzdHJva2U9IiM2MTYxNjEiIHN0cm9rZS13aWR0aD0iMC41Ii8+Cjwvc3ZnPgo=);
  --jp-icon-edit: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTMgMTcuMjVWMjFoMy43NUwxNy44MSA5Ljk0bC0zLjc1LTMuNzVMMyAxNy4yNXpNMjAuNzEgNy4wNGMuMzktLjM5LjM5LTEuMDIgMC0xLjQxbC0yLjM0LTIuMzRjLS4zOS0uMzktMS4wMi0uMzktMS40MSAwbC0xLjgzIDEuODMgMy43NSAzLjc1IDEuODMtMS44M3oiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-ellipses: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPGNpcmNsZSBjeD0iNSIgY3k9IjEyIiByPSIyIi8+CiAgICA8Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIyIi8+CiAgICA8Y2lyY2xlIGN4PSIxOSIgY3k9IjEyIiByPSIyIi8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-error: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KPGcgY2xhc3M9ImpwLWljb24zIiBmaWxsPSIjNjE2MTYxIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjE5IiByPSIyIi8+PHBhdGggZD0iTTEwIDNoNHYxMmgtNHoiLz48L2c+CjxwYXRoIGZpbGw9Im5vbmUiIGQ9Ik0wIDBoMjR2MjRIMHoiLz4KPC9zdmc+Cg==);
  --jp-icon-expand-all: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGgKICAgICAgICAgICAgZD0iTTggMmMxIDAgMTEgMCAxMiAwczIgMSAyIDJjMCAxIDAgMTEgMCAxMnMwIDItMiAyQzIwIDE0IDIwIDQgMjAgNFMxMCA0IDYgNGMwLTIgMS0yIDItMnoiIC8+CiAgICAgICAgPHBhdGgKICAgICAgICAgICAgZD0iTTE4IDhjMC0xLTEtMi0yLTJTNSA2IDQgNnMtMiAxLTIgMmMwIDEgMCAxMSAwIDEyczEgMiAyIDJjMSAwIDExIDAgMTIgMHMyLTEgMi0yYzAtMSAwLTExIDAtMTJ6bS0yIDB2MTJINFY4eiIgLz4KICAgICAgICA8cGF0aCBkPSJNMTEgMTBIOXYzSDZ2MmgzdjNoMnYtM2gzdi0yaC0zeiIgLz4KICAgIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-extension: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTIwLjUgMTFIMTlWN2MwLTEuMS0uOS0yLTItMmgtNFYzLjVDMTMgMi4xMiAxMS44OCAxIDEwLjUgMVM4IDIuMTIgOCAzLjVWNUg0Yy0xLjEgMC0xLjk5LjktMS45OSAydjMuOEgzLjVjMS40OSAwIDIuNyAxLjIxIDIuNyAyLjdzLTEuMjEgMi43LTIuNyAyLjdIMlYyMGMwIDEuMS45IDIgMiAyaDMuOHYtMS41YzAtMS40OSAxLjIxLTIuNyAyLjctMi43IDEuNDkgMCAyLjcgMS4yMSAyLjcgMi43VjIySDE3YzEuMSAwIDItLjkgMi0ydi00aDEuNWMxLjM4IDAgMi41LTEuMTIgMi41LTIuNVMyMS44OCAxMSAyMC41IDExeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-fast-forward: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTQgMThsOC41LTZMNCA2djEyem05LTEydjEybDguNS02TDEzIDZ6Ii8+CiAgICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-file-upload: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTkgMTZoNnYtNmg0bC03LTctNyA3aDR6bS00IDJoMTR2Mkg1eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-file: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8cGF0aCBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMTkuMyA4LjJsLTUuNS01LjVjLS4zLS4zLS43LS41LTEuMi0uNUgzLjljLS44LjEtMS42LjktMS42IDEuOHYxNC4xYzAgLjkuNyAxLjYgMS42IDEuNmgxNC4yYy45IDAgMS42LS43IDEuNi0xLjZWOS40Yy4xLS41LS4xLS45LS40LTEuMnptLTUuOC0zLjNsMy40IDMuNmgtMy40VjQuOXptMy45IDEyLjdINC43Yy0uMSAwLS4yIDAtLjItLjJWNC43YzAtLjIuMS0uMy4yLS4zaDcuMnY0LjRzMCAuOC4zIDEuMWMuMy4zIDEuMS4zIDEuMS4zaDQuM3Y3LjJzLS4xLjItLjIuMnoiLz4KPC9zdmc+Cg==);
  --jp-icon-filter-dot: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiNGRkYiPgogICAgPHBhdGggZD0iTTE0LDEyVjE5Ljg4QzE0LjA0LDIwLjE4IDEzLjk0LDIwLjUgMTMuNzEsMjAuNzFDMTMuMzIsMjEuMSAxMi42OSwyMS4xIDEyLjMsMjAuNzFMMTAuMjksMTguN0MxMC4wNiwxOC40NyA5Ljk2LDE4LjE2IDEwLDE3Ljg3VjEySDkuOTdMNC4yMSw0LjYyQzMuODcsNC4xOSAzLjk1LDMuNTYgNC4zOCwzLjIyQzQuNTcsMy4wOCA0Ljc4LDMgNSwzVjNIMTlWM0MxOS4yMiwzIDE5LjQzLDMuMDggMTkuNjIsMy4yMkMyMC4wNSwzLjU2IDIwLjEzLDQuMTkgMTkuNzksNC42MkwxNC4wMywxMkgxNFoiIC8+CiAgPC9nPgogIDxnIGNsYXNzPSJqcC1pY29uLWRvdCIgZmlsbD0iI0ZGRiI+CiAgICA8Y2lyY2xlIGN4PSIxOCIgY3k9IjE3IiByPSIzIj48L2NpcmNsZT4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-filter-list: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTEwIDE4aDR2LTJoLTR2MnpNMyA2djJoMThWNkgzem0zIDdoMTJ2LTJINnYyeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-filter: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiNGRkYiPgogICAgPHBhdGggZD0iTTE0LDEyVjE5Ljg4QzE0LjA0LDIwLjE4IDEzLjk0LDIwLjUgMTMuNzEsMjAuNzFDMTMuMzIsMjEuMSAxMi42OSwyMS4xIDEyLjMsMjAuNzFMMTAuMjksMTguN0MxMC4wNiwxOC40NyA5Ljk2LDE4LjE2IDEwLDE3Ljg3VjEySDkuOTdMNC4yMSw0LjYyQzMuODcsNC4xOSAzLjk1LDMuNTYgNC4zOCwzLjIyQzQuNTcsMy4wOCA0Ljc4LDMgNSwzVjNIMTlWM0MxOS4yMiwzIDE5LjQzLDMuMDggMTkuNjIsMy4yMkMyMC4wNSwzLjU2IDIwLjEzLDQuMTkgMTkuNzksNC42MkwxNC4wMywxMkgxNFoiIC8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-folder-favorite: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGhlaWdodD0iMjRweCIgdmlld0JveD0iMCAwIDI0IDI0IiB3aWR0aD0iMjRweCIgZmlsbD0iIzAwMDAwMCI+CiAgPHBhdGggZD0iTTAgMGgyNHYyNEgwVjB6IiBmaWxsPSJub25lIi8+PHBhdGggY2xhc3M9ImpwLWljb24zIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iIzYxNjE2MSIgZD0iTTIwIDZoLThsLTItMkg0Yy0xLjEgMC0yIC45LTIgMnYxMmMwIDEuMS45IDIgMiAyaDE2YzEuMSAwIDItLjkgMi0yVjhjMC0xLjEtLjktMi0yLTJ6bS0yLjA2IDExTDE1IDE1LjI4IDEyLjA2IDE3bC43OC0zLjMzLTIuNTktMi4yNCAzLjQxLS4yOUwxNSA4bDEuMzQgMy4xNCAzLjQxLjI5LTIuNTkgMi4yNC43OCAzLjMzeiIvPgo8L3N2Zz4K);
  --jp-icon-folder: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMTAgNEg0Yy0xLjEgMC0xLjk5LjktMS45OSAyTDIgMThjMCAxLjEuOSAyIDIgMmgxNmMxLjEgMCAyLS45IDItMlY4YzAtMS4xLS45LTItMi0yaC04bC0yLTJ6Ii8+Cjwvc3ZnPgo=);
  --jp-icon-home: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGhlaWdodD0iMjRweCIgdmlld0JveD0iMCAwIDI0IDI0IiB3aWR0aD0iMjRweCIgZmlsbD0iIzAwMDAwMCI+CiAgPHBhdGggZD0iTTAgMGgyNHYyNEgweiIgZmlsbD0ibm9uZSIvPjxwYXRoIGNsYXNzPSJqcC1pY29uMyBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiM2MTYxNjEiIGQ9Ik0xMCAyMHYtNmg0djZoNXYtOGgzTDEyIDMgMiAxMmgzdjh6Ii8+Cjwvc3ZnPgo=);
  --jp-icon-html5: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDUxMiA1MTIiPgogIDxwYXRoIGNsYXNzPSJqcC1pY29uMCBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiMwMDAiIGQ9Ik0xMDguNCAwaDIzdjIyLjhoMjEuMlYwaDIzdjY5aC0yM1Y0NmgtMjF2MjNoLTIzLjJNMjA2IDIzaC0yMC4zVjBoNjMuN3YyM0gyMjl2NDZoLTIzbTUzLjUtNjloMjQuMWwxNC44IDI0LjNMMzEzLjIgMGgyNC4xdjY5aC0yM1YzNC44bC0xNi4xIDI0LjgtMTYuMS0yNC44VjY5aC0yMi42bTg5LjItNjloMjN2NDYuMmgzMi42VjY5aC01NS42Ii8+CiAgPHBhdGggY2xhc3M9ImpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iI2U0NGQyNiIgZD0iTTEwNy42IDQ3MWwtMzMtMzcwLjRoMzYyLjhsLTMzIDM3MC4yTDI1NS43IDUxMiIvPgogIDxwYXRoIGNsYXNzPSJqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiNmMTY1MjkiIGQ9Ik0yNTYgNDgwLjVWMTMxaDE0OC4zTDM3NiA0NDciLz4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1zZWxlY3RhYmxlLWludmVyc2UiIGZpbGw9IiNlYmViZWIiIGQ9Ik0xNDIgMTc2LjNoMTE0djQ1LjRoLTY0LjJsNC4yIDQ2LjVoNjB2NDUuM0gxNTQuNG0yIDIyLjhIMjAybDMuMiAzNi4zIDUwLjggMTMuNnY0Ny40bC05My4yLTI2Ii8+CiAgPHBhdGggY2xhc3M9ImpwLWljb24tc2VsZWN0YWJsZS1pbnZlcnNlIiBmaWxsPSIjZmZmIiBkPSJNMzY5LjYgMTc2LjNIMjU1Ljh2NDUuNGgxMDkuNm0tNC4xIDQ2LjVIMjU1Ljh2NDUuNGg1NmwtNS4zIDU5LTUwLjcgMTMuNnY0Ny4ybDkzLTI1LjgiLz4KPC9zdmc+Cg==);
  --jp-icon-image: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1icmFuZDQganAtaWNvbi1zZWxlY3RhYmxlLWludmVyc2UiIGZpbGw9IiNGRkYiIGQ9Ik0yLjIgMi4yaDE3LjV2MTcuNUgyLjJ6Ii8+CiAgPHBhdGggY2xhc3M9ImpwLWljb24tYnJhbmQwIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iIzNGNTFCNSIgZD0iTTIuMiAyLjJ2MTcuNWgxNy41bC4xLTE3LjVIMi4yem0xMi4xIDIuMmMxLjIgMCAyLjIgMSAyLjIgMi4ycy0xIDIuMi0yLjIgMi4yLTIuMi0xLTIuMi0yLjIgMS0yLjIgMi4yLTIuMnpNNC40IDE3LjZsMy4zLTguOCAzLjMgNi42IDIuMi0zLjIgNC40IDUuNEg0LjR6Ii8+Cjwvc3ZnPgo=);
  --jp-icon-info: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDUwLjk3OCA1MC45NzgiPgoJPGcgY2xhc3M9ImpwLWljb24zIiBmaWxsPSIjNjE2MTYxIj4KCQk8cGF0aCBkPSJNNDMuNTIsNy40NThDMzguNzExLDIuNjQ4LDMyLjMwNywwLDI1LjQ4OSwwQzE4LjY3LDAsMTIuMjY2LDIuNjQ4LDcuNDU4LDcuNDU4CgkJCWMtOS45NDMsOS45NDEtOS45NDMsMjYuMTE5LDAsMzYuMDYyYzQuODA5LDQuODA5LDExLjIxMiw3LjQ1NiwxOC4wMzEsNy40NThjMCwwLDAuMDAxLDAsMC4wMDIsMAoJCQljNi44MTYsMCwxMy4yMjEtMi42NDgsMTguMDI5LTcuNDU4YzQuODA5LTQuODA5LDcuNDU3LTExLjIxMiw3LjQ1Ny0xOC4wM0M1MC45NzcsMTguNjcsNDguMzI4LDEyLjI2Niw0My41Miw3LjQ1OHoKCQkJIE00Mi4xMDYsNDIuMTA1Yy00LjQzMiw0LjQzMS0xMC4zMzIsNi44NzItMTYuNjE1LDYuODcyaC0wLjAwMmMtNi4yODUtMC4wMDEtMTIuMTg3LTIuNDQxLTE2LjYxNy02Ljg3MgoJCQljLTkuMTYyLTkuMTYzLTkuMTYyLTI0LjA3MSwwLTMzLjIzM0MxMy4zMDMsNC40NCwxOS4yMDQsMiwyNS40ODksMmM2LjI4NCwwLDEyLjE4NiwyLjQ0LDE2LjYxNyw2Ljg3MgoJCQljNC40MzEsNC40MzEsNi44NzEsMTAuMzMyLDYuODcxLDE2LjYxN0M0OC45NzcsMzEuNzcyLDQ2LjUzNiwzNy42NzUsNDIuMTA2LDQyLjEwNXoiLz4KCQk8cGF0aCBkPSJNMjMuNTc4LDMyLjIxOGMtMC4wMjMtMS43MzQsMC4xNDMtMy4wNTksMC40OTYtMy45NzJjMC4zNTMtMC45MTMsMS4xMS0xLjk5NywyLjI3Mi0zLjI1MwoJCQljMC40NjgtMC41MzYsMC45MjMtMS4wNjIsMS4zNjctMS41NzVjMC42MjYtMC43NTMsMS4xMDQtMS40NzgsMS40MzYtMi4xNzVjMC4zMzEtMC43MDcsMC40OTUtMS41NDEsMC40OTUtMi41CgkJCWMwLTEuMDk2LTAuMjYtMi4wODgtMC43NzktMi45NzljLTAuNTY1LTAuODc5LTEuNTAxLTEuMzM2LTIuODA2LTEuMzY5Yy0xLjgwMiwwLjA1Ny0yLjk4NSwwLjY2Ny0zLjU1LDEuODMyCgkJCWMtMC4zMDEsMC41MzUtMC41MDMsMS4xNDEtMC42MDcsMS44MTRjLTAuMTM5LDAuNzA3LTAuMjA3LDEuNDMyLTAuMjA3LDIuMTc0aC0yLjkzN2MtMC4wOTEtMi4yMDgsMC40MDctNC4xMTQsMS40OTMtNS43MTkKCQkJYzEuMDYyLTEuNjQsMi44NTUtMi40ODEsNS4zNzgtMi41MjdjMi4xNiwwLjAyMywzLjg3NCwwLjYwOCw1LjE0MSwxLjc1OGMxLjI3OCwxLjE2LDEuOTI5LDIuNzY0LDEuOTUsNC44MTEKCQkJYzAsMS4xNDItMC4xMzcsMi4xMTEtMC40MSwyLjkxMWMtMC4zMDksMC44NDUtMC43MzEsMS41OTMtMS4yNjgsMi4yNDNjLTAuNDkyLDAuNjUtMS4wNjgsMS4zMTgtMS43MywyLjAwMgoJCQljLTAuNjUsMC42OTctMS4zMTMsMS40NzktMS45ODcsMi4zNDZjLTAuMjM5LDAuMzc3LTAuNDI5LDAuNzc3LTAuNTY1LDEuMTk5Yy0wLjE2LDAuOTU5LTAuMjE3LDEuOTUxLTAuMTcxLDIuOTc5CgkJCUMyNi41ODksMzIuMjE4LDIzLjU3OCwzMi4yMTgsMjMuNTc4LDMyLjIxOHogTTIzLjU3OCwzOC4yMnYtMy40ODRoMy4wNzZ2My40ODRIMjMuNTc4eiIvPgoJPC9nPgo8L3N2Zz4K);
  --jp-icon-inspector: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtaW5zcGVjdG9yLWljb24tY29sb3IganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMjAgNEg0Yy0xLjEgMC0xLjk5LjktMS45OSAyTDIgMThjMCAxLjEuOSAyIDIgMmgxNmMxLjEgMCAyLS45IDItMlY2YzAtMS4xLS45LTItMi0yem0tNSAxNEg0di00aDExdjR6bTAtNUg0VjloMTF2NHptNSA1aC00VjloNHY5eiIvPgo8L3N2Zz4K);
  --jp-icon-json: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8ZyBjbGFzcz0ianAtanNvbi1pY29uLWNvbG9yIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iI0Y5QTgyNSI+CiAgICA8cGF0aCBkPSJNMjAuMiAxMS44Yy0xLjYgMC0xLjcuNS0xLjcgMSAwIC40LjEuOS4xIDEuMy4xLjUuMS45LjEgMS4zIDAgMS43LTEuNCAyLjMtMy41IDIuM2gtLjl2LTEuOWguNWMxLjEgMCAxLjQgMCAxLjQtLjggMC0uMyAwLS42LS4xLTEgMC0uNC0uMS0uOC0uMS0xLjIgMC0xLjMgMC0xLjggMS4zLTItMS4zLS4yLTEuMy0uNy0xLjMtMiAwLS40LjEtLjguMS0xLjIuMS0uNC4xLS43LjEtMSAwLS44LS40LS43LTEuNC0uOGgtLjVWNC4xaC45YzIuMiAwIDMuNS43IDMuNSAyLjMgMCAuNC0uMS45LS4xIDEuMy0uMS41LS4xLjktLjEgMS4zIDAgLjUuMiAxIDEuNyAxdjEuOHpNMS44IDEwLjFjMS42IDAgMS43LS41IDEuNy0xIDAtLjQtLjEtLjktLjEtMS4zLS4xLS41LS4xLS45LS4xLTEuMyAwLTEuNiAxLjQtMi4zIDMuNS0yLjNoLjl2MS45aC0uNWMtMSAwLTEuNCAwLTEuNC44IDAgLjMgMCAuNi4xIDEgMCAuMi4xLjYuMSAxIDAgMS4zIDAgMS44LTEuMyAyQzYgMTEuMiA2IDExLjcgNiAxM2MwIC40LS4xLjgtLjEgMS4yLS4xLjMtLjEuNy0uMSAxIDAgLjguMy44IDEuNC44aC41djEuOWgtLjljLTIuMSAwLTMuNS0uNi0zLjUtMi4zIDAtLjQuMS0uOS4xLTEuMy4xLS41LjEtLjkuMS0xLjMgMC0uNS0uMi0xLTEuNy0xdi0xLjl6Ii8+CiAgICA8Y2lyY2xlIGN4PSIxMSIgY3k9IjEzLjgiIHI9IjIuMSIvPgogICAgPGNpcmNsZSBjeD0iMTEiIGN5PSI4LjIiIHI9IjIuMSIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-julia: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDMyNSAzMDAiPgogIDxnIGNsYXNzPSJqcC1icmFuZDAganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjY2IzYzMzIj4KICAgIDxwYXRoIGQ9Ik0gMTUwLjg5ODQzOCAyMjUgQyAxNTAuODk4NDM4IDI2Ni40MjE4NzUgMTE3LjMyMDMxMiAzMDAgNzUuODk4NDM4IDMwMCBDIDM0LjQ3NjU2MiAzMDAgMC44OTg0MzggMjY2LjQyMTg3NSAwLjg5ODQzOCAyMjUgQyAwLjg5ODQzOCAxODMuNTc4MTI1IDM0LjQ3NjU2MiAxNTAgNzUuODk4NDM4IDE1MCBDIDExNy4zMjAzMTIgMTUwIDE1MC44OTg0MzggMTgzLjU3ODEyNSAxNTAuODk4NDM4IDIyNSIvPgogIDwvZz4KICA8ZyBjbGFzcz0ianAtYnJhbmQwIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iIzM4OTgyNiI+CiAgICA8cGF0aCBkPSJNIDIzNy41IDc1IEMgMjM3LjUgMTE2LjQyMTg3NSAyMDMuOTIxODc1IDE1MCAxNjIuNSAxNTAgQyAxMjEuMDc4MTI1IDE1MCA4Ny41IDExNi40MjE4NzUgODcuNSA3NSBDIDg3LjUgMzMuNTc4MTI1IDEyMS4wNzgxMjUgMCAxNjIuNSAwIEMgMjAzLjkyMTg3NSAwIDIzNy41IDMzLjU3ODEyNSAyMzcuNSA3NSIvPgogIDwvZz4KICA8ZyBjbGFzcz0ianAtYnJhbmQwIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iIzk1NThiMiI+CiAgICA8cGF0aCBkPSJNIDMyNC4xMDE1NjIgMjI1IEMgMzI0LjEwMTU2MiAyNjYuNDIxODc1IDI5MC41MjM0MzggMzAwIDI0OS4xMDE1NjIgMzAwIEMgMjA3LjY3OTY4OCAzMDAgMTc0LjEwMTU2MiAyNjYuNDIxODc1IDE3NC4xMDE1NjIgMjI1IEMgMTc0LjEwMTU2MiAxODMuNTc4MTI1IDIwNy42Nzk2ODggMTUwIDI0OS4xMDE1NjIgMTUwIEMgMjkwLjUyMzQzOCAxNTAgMzI0LjEwMTU2MiAxODMuNTc4MTI1IDMyNC4xMDE1NjIgMjI1Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-jupyter-favicon: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTUyIiBoZWlnaHQ9IjE2NSIgdmlld0JveD0iMCAwIDE1MiAxNjUiIHZlcnNpb249IjEuMSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgPGcgY2xhc3M9ImpwLWp1cHl0ZXItaWNvbi1jb2xvciIgZmlsbD0iI0YzNzcyNiI+CiAgICA8cGF0aCB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLjA3ODk0NywgMTEwLjU4MjkyNykiIGQ9Ik03NS45NDIyODQyLDI5LjU4MDQ1NjEgQzQzLjMwMjM5NDcsMjkuNTgwNDU2MSAxNC43OTY3ODMyLDE3LjY1MzQ2MzQgMCwwIEM1LjUxMDgzMjExLDE1Ljg0MDY4MjkgMTUuNzgxNTM4OSwyOS41NjY3NzMyIDI5LjM5MDQ5NDcsMzkuMjc4NDE3MSBDNDIuOTk5Nyw0OC45ODk4NTM3IDU5LjI3MzcsNTQuMjA2NzgwNSA3NS45NjA1Nzg5LDU0LjIwNjc4MDUgQzkyLjY0NzQ1NzksNTQuMjA2NzgwNSAxMDguOTIxNDU4LDQ4Ljk4OTg1MzcgMTIyLjUzMDY2MywzOS4yNzg0MTcxIEMxMzYuMTM5NDUzLDI5LjU2Njc3MzIgMTQ2LjQxMDI4NCwxNS44NDA2ODI5IDE1MS45MjExNTgsMCBDMTM3LjA4Nzg2OCwxNy42NTM0NjM0IDEwOC41ODI1ODksMjkuNTgwNDU2MSA3NS45NDIyODQyLDI5LjU4MDQ1NjEgTDc1Ljk0MjI4NDIsMjkuNTgwNDU2MSBaIiAvPgogICAgPHBhdGggdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMC4wMzczNjgsIDAuNzA0ODc4KSIgZD0iTTc1Ljk3ODQ1NzksMjQuNjI2NDA3MyBDMTA4LjYxODc2MywyNC42MjY0MDczIDEzNy4xMjQ0NTgsMzYuNTUzNDQxNSAxNTEuOTIxMTU4LDU0LjIwNjc4MDUgQzE0Ni40MTAyODQsMzguMzY2MjIyIDEzNi4xMzk0NTMsMjQuNjQwMTMxNyAxMjIuNTMwNjYzLDE0LjkyODQ4NzggQzEwOC45MjE0NTgsNS4yMTY4NDM5IDkyLjY0NzQ1NzksMCA3NS45NjA1Nzg5LDAgQzU5LjI3MzcsMCA0Mi45OTk3LDUuMjE2ODQzOSAyOS4zOTA0OTQ3LDE0LjkyODQ4NzggQzE1Ljc4MTUzODksMjQuNjQwMTMxNyA1LjUxMDgzMjExLDM4LjM2NjIyMiAwLDU0LjIwNjc4MDUgQzE0LjgzMzA4MTYsMzYuNTg5OTI5MyA0My4zMzg1Njg0LDI0LjYyNjQwNzMgNzUuOTc4NDU3OSwyNC42MjY0MDczIEw3NS45Nzg0NTc5LDI0LjYyNjQwNzMgWiIgLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-jupyter: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMzkiIGhlaWdodD0iNTEiIHZpZXdCb3g9IjAgMCAzOSA1MSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgtMTYzOCAtMjI4MSkiPgogICAgIDxnIGNsYXNzPSJqcC1qdXB5dGVyLWljb24tY29sb3IiIGZpbGw9IiNGMzc3MjYiPgogICAgICA8cGF0aCB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxNjM5Ljc0IDIzMTEuOTgpIiBkPSJNIDE4LjI2NDYgNy4xMzQxMUMgMTAuNDE0NSA3LjEzNDExIDMuNTU4NzIgNC4yNTc2IDAgMEMgMS4zMjUzOSAzLjgyMDQgMy43OTU1NiA3LjEzMDgxIDcuMDY4NiA5LjQ3MzAzQyAxMC4zNDE3IDExLjgxNTIgMTQuMjU1NyAxMy4wNzM0IDE4LjI2OSAxMy4wNzM0QyAyMi4yODIzIDEzLjA3MzQgMjYuMTk2MyAxMS44MTUyIDI5LjQ2OTQgOS40NzMwM0MgMzIuNzQyNCA3LjEzMDgxIDM1LjIxMjYgMy44MjA0IDM2LjUzOCAwQyAzMi45NzA1IDQuMjU3NiAyNi4xMTQ4IDcuMTM0MTEgMTguMjY0NiA3LjEzNDExWiIvPgogICAgICA8cGF0aCB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxNjM5LjczIDIyODUuNDgpIiBkPSJNIDE4LjI3MzMgNS45MzkzMUMgMjYuMTIzNSA1LjkzOTMxIDMyLjk3OTMgOC44MTU4MyAzNi41MzggMTMuMDczNEMgMzUuMjEyNiA5LjI1MzAzIDMyLjc0MjQgNS45NDI2MiAyOS40Njk0IDMuNjAwNEMgMjYuMTk2MyAxLjI1ODE4IDIyLjI4MjMgMCAxOC4yNjkgMEMgMTQuMjU1NyAwIDEwLjM0MTcgMS4yNTgxOCA3LjA2ODYgMy42MDA0QyAzLjc5NTU2IDUuOTQyNjIgMS4zMjUzOSA5LjI1MzAzIDAgMTMuMDczNEMgMy41Njc0NSA4LjgyNDYzIDEwLjQyMzIgNS45MzkzMSAxOC4yNzMzIDUuOTM5MzFaIi8+CiAgICA8L2c+CiAgICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgICA8cGF0aCB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxNjY5LjMgMjI4MS4zMSkiIGQ9Ik0gNS44OTM1MyAyLjg0NEMgNS45MTg4OSAzLjQzMTY1IDUuNzcwODUgNC4wMTM2NyA1LjQ2ODE1IDQuNTE2NDVDIDUuMTY1NDUgNS4wMTkyMiA0LjcyMTY4IDUuNDIwMTUgNC4xOTI5OSA1LjY2ODUxQyAzLjY2NDMgNS45MTY4OCAzLjA3NDQ0IDYuMDAxNTEgMi40OTgwNSA1LjkxMTcxQyAxLjkyMTY2IDUuODIxOSAxLjM4NDYzIDUuNTYxNyAwLjk1NDg5OCA1LjE2NDAxQyAwLjUyNTE3IDQuNzY2MzMgMC4yMjIwNTYgNC4yNDkwMyAwLjA4MzkwMzcgMy42Nzc1N0MgLTAuMDU0MjQ4MyAzLjEwNjExIC0wLjAyMTIzIDIuNTA2MTcgMC4xNzg3ODEgMS45NTM2NEMgMC4zNzg3OTMgMS40MDExIDAuNzM2ODA5IDAuOTIwODE3IDEuMjA3NTQgMC41NzM1MzhDIDEuNjc4MjYgMC4yMjYyNTkgMi4yNDA1NSAwLjAyNzU5MTkgMi44MjMyNiAwLjAwMjY3MjI5QyAzLjYwMzg5IC0wLjAzMDcxMTUgNC4zNjU3MyAwLjI0OTc4OSA0Ljk0MTQyIDAuNzgyNTUxQyA1LjUxNzExIDEuMzE1MzEgNS44NTk1NiAyLjA1Njc2IDUuODkzNTMgMi44NDRaIi8+CiAgICAgIDxwYXRoIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE2MzkuOCAyMzIzLjgxKSIgZD0iTSA3LjQyNzg5IDMuNTgzMzhDIDcuNDYwMDggNC4zMjQzIDcuMjczNTUgNS4wNTgxOSA2Ljg5MTkzIDUuNjkyMTNDIDYuNTEwMzEgNi4zMjYwNyA1Ljk1MDc1IDYuODMxNTYgNS4yODQxMSA3LjE0NDZDIDQuNjE3NDcgNy40NTc2MyAzLjg3MzcxIDcuNTY0MTQgMy4xNDcwMiA3LjQ1MDYzQyAyLjQyMDMyIDcuMzM3MTIgMS43NDMzNiA3LjAwODcgMS4yMDE4NCA2LjUwNjk1QyAwLjY2MDMyOCA2LjAwNTIgMC4yNzg2MSA1LjM1MjY4IDAuMTA1MDE3IDQuNjMyMDJDIC0wLjA2ODU3NTcgMy45MTEzNSAtMC4wMjYyMzYxIDMuMTU0OTQgMC4yMjY2NzUgMi40NTg1NkMgMC40Nzk1ODcgMS43NjIxNyAwLjkzMTY5NyAxLjE1NzEzIDEuNTI1NzYgMC43MjAwMzNDIDIuMTE5ODMgMC4yODI5MzUgMi44MjkxNCAwLjAzMzQzOTUgMy41NjM4OSAwLjAwMzEzMzQ0QyA0LjU0NjY3IC0wLjAzNzQwMzMgNS41MDUyOSAwLjMxNjcwNiA2LjIyOTYxIDAuOTg3ODM1QyA2Ljk1MzkzIDEuNjU4OTYgNy4zODQ4NCAyLjU5MjM1IDcuNDI3ODkgMy41ODMzOEwgNy40Mjc4OSAzLjU4MzM4WiIvPgogICAgICA8cGF0aCB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxNjM4LjM2IDIyODYuMDYpIiBkPSJNIDIuMjc0NzEgNC4zOTYyOUMgMS44NDM2MyA0LjQxNTA4IDEuNDE2NzEgNC4zMDQ0NSAxLjA0Nzk5IDQuMDc4NDNDIDAuNjc5MjY4IDMuODUyNCAwLjM4NTMyOCAzLjUyMTE0IDAuMjAzMzcxIDMuMTI2NTZDIDAuMDIxNDEzNiAyLjczMTk4IC0wLjA0MDM3OTggMi4yOTE4MyAwLjAyNTgxMTYgMS44NjE4MUMgMC4wOTIwMDMxIDEuNDMxOCAwLjI4MzIwNCAxLjAzMTI2IDAuNTc1MjEzIDAuNzEwODgzQyAwLjg2NzIyMiAwLjM5MDUxIDEuMjQ2OTEgMC4xNjQ3MDggMS42NjYyMiAwLjA2MjA1OTJDIDIuMDg1NTMgLTAuMDQwNTg5NyAyLjUyNTYxIC0wLjAxNTQ3MTQgMi45MzA3NiAwLjEzNDIzNUMgMy4zMzU5MSAwLjI4Mzk0MSAzLjY4NzkyIDAuNTUxNTA1IDMuOTQyMjIgMC45MDMwNkMgNC4xOTY1MiAxLjI1NDYyIDQuMzQxNjkgMS42NzQzNiA0LjM1OTM1IDIuMTA5MTZDIDQuMzgyOTkgMi42OTEwNyA0LjE3Njc4IDMuMjU4NjkgMy43ODU5NyAzLjY4NzQ2QyAzLjM5NTE2IDQuMTE2MjQgMi44NTE2NiA0LjM3MTE2IDIuMjc0NzEgNC4zOTYyOUwgMi4yNzQ3MSA0LjM5NjI5WiIvPgogICAgPC9nPgogIDwvZz4+Cjwvc3ZnPgo=);
  --jp-icon-jupyterlab-wordmark: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyMDAiIHZpZXdCb3g9IjAgMCAxODYwLjggNDc1Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjIiIGZpbGw9IiM0RTRFNEUiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDQ4MC4xMzY0MDEsIDY0LjI3MTQ5MykiPgogICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMC4wMDAwMDAsIDU4Ljg3NTU2NikiPgogICAgICA8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgwLjA4NzYwMywgMC4xNDAyOTQpIj4KICAgICAgICA8cGF0aCBkPSJNLTQyNi45LDE2OS44YzAsNDguNy0zLjcsNjQuNy0xMy42LDc2LjRjLTEwLjgsMTAtMjUsMTUuNS0zOS43LDE1LjVsMy43LDI5IGMyMi44LDAuMyw0NC44LTcuOSw2MS45LTIzLjFjMTcuOC0xOC41LDI0LTQ0LjEsMjQtODMuM1YwSC00Mjd2MTcwLjFMLTQyNi45LDE2OS44TC00MjYuOSwxNjkuOHoiLz4KICAgICAgPC9nPgogICAgPC9nPgogICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTU1LjA0NTI5NiwgNTYuODM3MTA0KSI+CiAgICAgIDxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDEuNTYyNDUzLCAxLjc5OTg0MikiPgogICAgICAgIDxwYXRoIGQ9Ik0tMzEyLDE0OGMwLDIxLDAsMzkuNSwxLjcsNTUuNGgtMzEuOGwtMi4xLTMzLjNoLTAuOGMtNi43LDExLjYtMTYuNCwyMS4zLTI4LDI3LjkgYy0xMS42LDYuNi0yNC44LDEwLTM4LjIsOS44Yy0zMS40LDAtNjktMTcuNy02OS04OVYwaDM2LjR2MTEyLjdjMCwzOC43LDExLjYsNjQuNyw0NC42LDY0LjdjMTAuMy0wLjIsMjAuNC0zLjUsMjguOS05LjQgYzguNS01LjksMTUuMS0xNC4zLDE4LjktMjMuOWMyLjItNi4xLDMuMy0xMi41LDMuMy0xOC45VjAuMmgzNi40VjE0OEgtMzEyTC0zMTIsMTQ4eiIvPgogICAgICA8L2c+CiAgICA8L2c+CiAgICA8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgzOTAuMDEzMzIyLCA1My40Nzk2MzgpIj4KICAgICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMS43MDY0NTgsIDAuMjMxNDI1KSI+CiAgICAgICAgPHBhdGggZD0iTS00NzguNiw3MS40YzAtMjYtMC44LTQ3LTEuNy02Ni43aDMyLjdsMS43LDM0LjhoMC44YzcuMS0xMi41LDE3LjUtMjIuOCwzMC4xLTI5LjcgYzEyLjUtNywyNi43LTEwLjMsNDEtOS44YzQ4LjMsMCw4NC43LDQxLjcsODQuNywxMDMuM2MwLDczLjEtNDMuNywxMDkuMi05MSwxMDkuMmMtMTIuMSwwLjUtMjQuMi0yLjItMzUtNy44IGMtMTAuOC01LjYtMTkuOS0xMy45LTI2LjYtMjQuMmgtMC44VjI5MWgtMzZ2LTIyMEwtNDc4LjYsNzEuNEwtNDc4LjYsNzEuNHogTS00NDIuNiwxMjUuNmMwLjEsNS4xLDAuNiwxMC4xLDEuNywxNS4xIGMzLDEyLjMsOS45LDIzLjMsMTkuOCwzMS4xYzkuOSw3LjgsMjIuMSwxMi4xLDM0LjcsMTIuMWMzOC41LDAsNjAuNy0zMS45LDYwLjctNzguNWMwLTQwLjctMjEuMS03NS42LTU5LjUtNzUuNiBjLTEyLjksMC40LTI1LjMsNS4xLTM1LjMsMTMuNGMtOS45LDguMy0xNi45LDE5LjctMTkuNiwzMi40Yy0xLjUsNC45LTIuMywxMC0yLjUsMTUuMVYxMjUuNkwtNDQyLjYsMTI1LjZMLTQ0Mi42LDEyNS42eiIvPgogICAgICA8L2c+CiAgICA8L2c+CiAgICA8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSg2MDYuNzQwNzI2LCA1Ni44MzcxMDQpIj4KICAgICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMC43NTEyMjYsIDEuOTg5Mjk5KSI+CiAgICAgICAgPHBhdGggZD0iTS00NDAuOCwwbDQzLjcsMTIwLjFjNC41LDEzLjQsOS41LDI5LjQsMTIuOCw0MS43aDAuOGMzLjctMTIuMiw3LjktMjcuNywxMi44LTQyLjQgbDM5LjctMTE5LjJoMzguNUwtMzQ2LjksMTQ1Yy0yNiw2OS43LTQzLjcsMTA1LjQtNjguNiwxMjcuMmMtMTIuNSwxMS43LTI3LjksMjAtNDQuNiwyMy45bC05LjEtMzEuMSBjMTEuNy0zLjksMjIuNS0xMC4xLDMxLjgtMTguMWMxMy4yLTExLjEsMjMuNy0yNS4yLDMwLjYtNDEuMmMxLjUtMi44LDIuNS01LjcsMi45LTguOGMtMC4zLTMuMy0xLjItNi42LTIuNS05LjdMLTQ4MC4yLDAuMSBoMzkuN0wtNDQwLjgsMEwtNDQwLjgsMHoiLz4KICAgICAgPC9nPgogICAgPC9nPgogICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoODIyLjc0ODEwNCwgMC4wMDAwMDApIj4KICAgICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMS40NjQwNTAsIDAuMzc4OTE0KSI+CiAgICAgICAgPHBhdGggZD0iTS00MTMuNywwdjU4LjNoNTJ2MjguMmgtNTJWMTk2YzAsMjUsNywzOS41LDI3LjMsMzkuNWM3LjEsMC4xLDE0LjItMC43LDIxLjEtMi41IGwxLjcsMjcuN2MtMTAuMywzLjctMjEuMyw1LjQtMzIuMiw1Yy03LjMsMC40LTE0LjYtMC43LTIxLjMtMy40Yy02LjgtMi43LTEyLjktNi44LTE3LjktMTIuMWMtMTAuMy0xMC45LTE0LjEtMjktMTQuMS01Mi45IFY4Ni41aC0zMVY1OC4zaDMxVjkuNkwtNDEzLjcsMEwtNDEzLjcsMHoiLz4KICAgICAgPC9nPgogICAgPC9nPgogICAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoOTc0LjQzMzI4NiwgNTMuNDc5NjM4KSI+CiAgICAgIDxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAuOTkwMDM0LCAwLjYxMDMzOSkiPgogICAgICAgIDxwYXRoIGQ9Ik0tNDQ1LjgsMTEzYzAuOCw1MCwzMi4yLDcwLjYsNjguNiw3MC42YzE5LDAuNiwzNy45LTMsNTUuMy0xMC41bDYuMiwyNi40IGMtMjAuOSw4LjktNDMuNSwxMy4xLTY2LjIsMTIuNmMtNjEuNSwwLTk4LjMtNDEuMi05OC4zLTEwMi41Qy00ODAuMiw0OC4yLTQ0NC43LDAtMzg2LjUsMGM2NS4yLDAsODIuNyw1OC4zLDgyLjcsOTUuNyBjLTAuMSw1LjgtMC41LDExLjUtMS4yLDE3LjJoLTE0MC42SC00NDUuOEwtNDQ1LjgsMTEzeiBNLTMzOS4yLDg2LjZjMC40LTIzLjUtOS41LTYwLjEtNTAuNC02MC4xIGMtMzYuOCwwLTUyLjgsMzQuNC01NS43LDYwLjFILTMzOS4yTC0zMzkuMiw4Ni42TC0zMzkuMiw4Ni42eiIvPgogICAgICA8L2c+CiAgICA8L2c+CiAgICA8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxMjAxLjk2MTA1OCwgNTMuNDc5NjM4KSI+CiAgICAgIDxnIHRyYW5zZm9ybT0idHJhbnNsYXRlKDEuMTc5NjQwLCAwLjcwNTA2OCkiPgogICAgICAgIDxwYXRoIGQ9Ik0tNDc4LjYsNjhjMC0yMy45LTAuNC00NC41LTEuNy02My40aDMxLjhsMS4yLDM5LjloMS43YzkuMS0yNy4zLDMxLTQ0LjUsNTUuMy00NC41IGMzLjUtMC4xLDcsMC40LDEwLjMsMS4ydjM0LjhjLTQuMS0wLjktOC4yLTEuMy0xMi40LTEuMmMtMjUuNiwwLTQzLjcsMTkuNy00OC43LDQ3LjRjLTEsNS43LTEuNiwxMS41LTEuNywxNy4ydjEwOC4zaC0zNlY2OCBMLTQ3OC42LDY4eiIvPgogICAgICA8L2c+CiAgICA8L2c+CiAgPC9nPgoKICA8ZyBjbGFzcz0ianAtaWNvbi13YXJuMCIgZmlsbD0iI0YzNzcyNiI+CiAgICA8cGF0aCBkPSJNMTM1Mi4zLDMyNi4yaDM3VjI4aC0zN1YzMjYuMnogTTE2MDQuOCwzMjYuMmMtMi41LTEzLjktMy40LTMxLjEtMy40LTQ4Ljd2LTc2IGMwLTQwLjctMTUuMS04My4xLTc3LjMtODMuMWMtMjUuNiwwLTUwLDcuMS02Ni44LDE4LjFsOC40LDI0LjRjMTQuMy05LjIsMzQtMTUuMSw1My0xNS4xYzQxLjYsMCw0Ni4yLDMwLjIsNDYuMiw0N3Y0LjIgYy03OC42LTAuNC0xMjIuMywyNi41LTEyMi4zLDc1LjZjMCwyOS40LDIxLDU4LjQsNjIuMiw1OC40YzI5LDAsNTAuOS0xNC4zLDYyLjItMzAuMmgxLjNsMi45LDI1LjZIMTYwNC44eiBNMTU2NS43LDI1Ny43IGMwLDMuOC0wLjgsOC0yLjEsMTEuOGMtNS45LDE3LjItMjIuNywzNC00OS4yLDM0Yy0xOC45LDAtMzQuOS0xMS4zLTM0LjktMzUuM2MwLTM5LjUsNDUuOC00Ni42LDg2LjItNDUuOFYyNTcuN3ogTTE2OTguNSwzMjYuMiBsMS43LTMzLjZoMS4zYzE1LjEsMjYuOSwzOC43LDM4LjIsNjguMSwzOC4yYzQ1LjQsMCw5MS4yLTM2LjEsOTEuMi0xMDguOGMwLjQtNjEuNy0zNS4zLTEwMy43LTg1LjctMTAzLjcgYy0zMi44LDAtNTYuMywxNC43LTY5LjMsMzcuNGgtMC44VjI4aC0zNi42djI0NS43YzAsMTguMS0wLjgsMzguNi0xLjcsNTIuNUgxNjk4LjV6IE0xNzA0LjgsMjA4LjJjMC01LjksMS4zLTEwLjksMi4xLTE1LjEgYzcuNi0yOC4xLDMxLjEtNDUuNCw1Ni4zLTQ1LjRjMzkuNSwwLDYwLjUsMzQuOSw2MC41LDc1LjZjMCw0Ni42LTIzLjEsNzguMS02MS44LDc4LjFjLTI2LjksMC00OC4zLTE3LjYtNTUuNS00My4zIGMtMC44LTQuMi0xLjctOC44LTEuNy0xMy40VjIwOC4yeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-kernel: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxwYXRoIGNsYXNzPSJqcC1pY29uMiIgZmlsbD0iIzYxNjE2MSIgZD0iTTE1IDlIOXY2aDZWOXptLTIgNGgtMnYtMmgydjJ6bTgtMlY5aC0yVjdjMC0xLjEtLjktMi0yLTJoLTJWM2gtMnYyaC0yVjNIOXYySDdjLTEuMSAwLTIgLjktMiAydjJIM3YyaDJ2MkgzdjJoMnYyYzAgMS4xLjkgMiAyIDJoMnYyaDJ2LTJoMnYyaDJ2LTJoMmMxLjEgMCAyLS45IDItMnYtMmgydi0yaC0ydi0yaDJ6bS00IDZIN1Y3aDEwdjEweiIvPgo8L3N2Zz4K);
  --jp-icon-keyboard: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMjAgNUg0Yy0xLjEgMC0xLjk5LjktMS45OSAyTDIgMTdjMCAxLjEuOSAyIDIgMmgxNmMxLjEgMCAyLS45IDItMlY3YzAtMS4xLS45LTItMi0yem0tOSAzaDJ2MmgtMlY4em0wIDNoMnYyaC0ydi0yek04IDhoMnYySDhWOHptMCAzaDJ2Mkg4di0yem0tMSAySDV2LTJoMnYyem0wLTNINVY4aDJ2MnptOSA3SDh2LTJoOHYyem0wLTRoLTJ2LTJoMnYyem0wLTNoLTJWOGgydjJ6bTMgM2gtMnYtMmgydjJ6bTAtM2gtMlY4aDJ2MnoiLz4KPC9zdmc+Cg==);
  --jp-icon-launch: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMzIgMzIiIHdpZHRoPSIzMiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxwYXRoIGQ9Ik0yNiwyOEg2YTIuMDAyNywyLjAwMjcsMCwwLDEtMi0yVjZBMi4wMDI3LDIuMDAyNywwLDAsMSw2LDRIMTZWNkg2VjI2SDI2VjE2aDJWMjZBMi4wMDI3LDIuMDAyNywwLDAsMSwyNiwyOFoiLz4KICAgIDxwb2x5Z29uIHBvaW50cz0iMjAgMiAyMCA0IDI2LjU4NiA0IDE4IDEyLjU4NiAxOS40MTQgMTQgMjggNS40MTQgMjggMTIgMzAgMTIgMzAgMiAyMCAyIi8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-launcher: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMTkgMTlINVY1aDdWM0g1YTIgMiAwIDAwLTIgMnYxNGEyIDIgMCAwMDIgMmgxNGMxLjEgMCAyLS45IDItMnYtN2gtMnY3ek0xNCAzdjJoMy41OWwtOS44MyA5LjgzIDEuNDEgMS40MUwxOSA2LjQxVjEwaDJWM2gtN3oiLz4KPC9zdmc+Cg==);
  --jp-icon-line-form: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxwYXRoIGZpbGw9IndoaXRlIiBkPSJNNS44OCA0LjEyTDEzLjc2IDEybC03Ljg4IDcuODhMOCAyMmwxMC0xMEw4IDJ6Ii8+Cjwvc3ZnPgo=);
  --jp-icon-link: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTMuOSAxMmMwLTEuNzEgMS4zOS0zLjEgMy4xLTMuMWg0VjdIN2MtMi43NiAwLTUgMi4yNC01IDVzMi4yNCA1IDUgNWg0di0xLjlIN2MtMS43MSAwLTMuMS0xLjM5LTMuMS0zLjF6TTggMTNoOHYtMkg4djJ6bTktNmgtNHYxLjloNGMxLjcxIDAgMy4xIDEuMzkgMy4xIDMuMXMtMS4zOSAzLjEtMy4xIDMuMWgtNFYxN2g0YzIuNzYgMCA1LTIuMjQgNS01cy0yLjI0LTUtNS01eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-list: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICAgIDxwYXRoIGNsYXNzPSJqcC1pY29uMiBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiM2MTYxNjEiIGQ9Ik0xOSA1djE0SDVWNWgxNG0xLjEtMkgzLjljLS41IDAtLjkuNC0uOS45djE2LjJjMCAuNC40LjkuOS45aDE2LjJjLjQgMCAuOS0uNS45LS45VjMuOWMwLS41LS41LS45LS45LS45ek0xMSA3aDZ2MmgtNlY3em0wIDRoNnYyaC02di0yem0wIDRoNnYyaC02ek03IDdoMnYySDd6bTAgNGgydjJIN3ptMCA0aDJ2Mkg3eiIvPgo8L3N2Zz4K);
  --jp-icon-markdown: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1jb250cmFzdDAganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjN0IxRkEyIiBkPSJNNSAxNC45aDEybC02LjEgNnptOS40LTYuOGMwLTEuMy0uMS0yLjktLjEtNC41LS40IDEuNC0uOSAyLjktMS4zIDQuM2wtMS4zIDQuM2gtMkw4LjUgNy45Yy0uNC0xLjMtLjctMi45LTEtNC4zLS4xIDEuNi0uMSAzLjItLjIgNC42TDcgMTIuNEg0LjhsLjctMTFoMy4zTDEwIDVjLjQgMS4yLjcgMi43IDEgMy45LjMtMS4yLjctMi42IDEtMy45bDEuMi0zLjdoMy4zbC42IDExaC0yLjRsLS4zLTQuMnoiLz4KPC9zdmc+Cg==);
  --jp-icon-move-down: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTQiIGhlaWdodD0iMTQiIHZpZXdCb3g9IjAgMCAxNCAxNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggY2xhc3M9ImpwLWljb24zIiBkPSJNMTIuNDcxIDcuNTI4OTlDMTIuNzYzMiA3LjIzNjg0IDEyLjc2MzIgNi43NjMxNiAxMi40NzEgNi40NzEwMVY2LjQ3MTAxQzEyLjE3OSA2LjE3OTA1IDExLjcwNTcgNi4xNzg4NCAxMS40MTM1IDYuNDcwNTRMNy43NSAxMC4xMjc1VjEuNzVDNy43NSAxLjMzNTc5IDcuNDE0MjEgMSA3IDFWMUM2LjU4NTc5IDEgNi4yNSAxLjMzNTc5IDYuMjUgMS43NVYxMC4xMjc1TDIuNTk3MjYgNi40NjgyMkMyLjMwMzM4IDYuMTczODEgMS44MjY0MSA2LjE3MzU5IDEuNTMyMjYgNi40Njc3NFY2LjQ2Nzc0QzEuMjM4MyA2Ljc2MTcgMS4yMzgzIDcuMjM4MyAxLjUzMjI2IDcuNTMyMjZMNi4yOTI4OSAxMi4yOTI5QzYuNjgzNDIgMTIuNjgzNCA3LjMxNjU4IDEyLjY4MzQgNy43MDcxMSAxMi4yOTI5TDEyLjQ3MSA3LjUyODk5WiIgZmlsbD0iIzYxNjE2MSIvPgo8L3N2Zz4K);
  --jp-icon-move-up: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTQiIGhlaWdodD0iMTQiIHZpZXdCb3g9IjAgMCAxNCAxNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPHBhdGggY2xhc3M9ImpwLWljb24zIiBkPSJNMS41Mjg5OSA2LjQ3MTAxQzEuMjM2ODQgNi43NjMxNiAxLjIzNjg0IDcuMjM2ODQgMS41Mjg5OSA3LjUyODk5VjcuNTI4OTlDMS44MjA5NSA3LjgyMDk1IDIuMjk0MjYgNy44MjExNiAyLjU4NjQ5IDcuNTI5NDZMNi4yNSAzLjg3MjVWMTIuMjVDNi4yNSAxMi42NjQyIDYuNTg1NzkgMTMgNyAxM1YxM0M3LjQxNDIxIDEzIDcuNzUgMTIuNjY0MiA3Ljc1IDEyLjI1VjMuODcyNUwxMS40MDI3IDcuNTMxNzhDMTEuNjk2NiA3LjgyNjE5IDEyLjE3MzYgNy44MjY0MSAxMi40Njc3IDcuNTMyMjZWNy41MzIyNkMxMi43NjE3IDcuMjM4MyAxMi43NjE3IDYuNzYxNyAxMi40Njc3IDYuNDY3NzRMNy43MDcxMSAxLjcwNzExQzcuMzE2NTggMS4zMTY1OCA2LjY4MzQyIDEuMzE2NTggNi4yOTI4OSAxLjcwNzExTDEuNTI4OTkgNi40NzEwMVoiIGZpbGw9IiM2MTYxNjEiLz4KPC9zdmc+Cg==);
  --jp-icon-new-folder: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTIwIDZoLThsLTItMkg0Yy0xLjExIDAtMS45OS44OS0xLjk5IDJMMiAxOGMwIDEuMTEuODkgMiAyIDJoMTZjMS4xMSAwIDItLjg5IDItMlY4YzAtMS4xMS0uODktMi0yLTJ6bS0xIDhoLTN2M2gtMnYtM2gtM3YtMmgzVjloMnYzaDN2MnoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-not-trusted: url(data:image/svg+xml;base64,PHN2ZyBmaWxsPSJub25lIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI1IDI1Ij4KICAgIDxwYXRoIGNsYXNzPSJqcC1pY29uMiIgc3Ryb2tlPSIjMzMzMzMzIiBzdHJva2Utd2lkdGg9IjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDMgMykiIGQ9Ik0xLjg2MDk0IDExLjQ0MDlDMC44MjY0NDggOC43NzAyNyAwLjg2Mzc3OSA2LjA1NzY0IDEuMjQ5MDcgNC4xOTkzMkMyLjQ4MjA2IDMuOTMzNDcgNC4wODA2OCAzLjQwMzQ3IDUuNjAxMDIgMi44NDQ5QzcuMjM1NDkgMi4yNDQ0IDguODU2NjYgMS41ODE1IDkuOTg3NiAxLjA5NTM5QzExLjA1OTcgMS41ODM0MSAxMi42MDk0IDIuMjQ0NCAxNC4yMTggMi44NDMzOUMxNS43NTAzIDMuNDEzOTQgMTcuMzk5NSAzLjk1MjU4IDE4Ljc1MzkgNC4yMTM4NUMxOS4xMzY0IDYuMDcxNzcgMTkuMTcwOSA4Ljc3NzIyIDE4LjEzOSAxMS40NDA5QzE3LjAzMDMgMTQuMzAzMiAxNC42NjY4IDE3LjE4NDQgOS45OTk5OSAxOC45MzU0QzUuMzMzMTkgMTcuMTg0NCAyLjk2OTY4IDE0LjMwMzIgMS44NjA5NCAxMS40NDA5WiIvPgogICAgPHBhdGggY2xhc3M9ImpwLWljb24yIiBzdHJva2U9IiMzMzMzMzMiIHN0cm9rZS13aWR0aD0iMiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoOS4zMTU5MiA5LjMyMDMxKSIgZD0iTTcuMzY4NDIgMEwwIDcuMzY0NzkiLz4KICAgIDxwYXRoIGNsYXNzPSJqcC1pY29uMiIgc3Ryb2tlPSIjMzMzMzMzIiBzdHJva2Utd2lkdGg9IjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDkuMzE1OTIgMTYuNjgzNikgc2NhbGUoMSAtMSkiIGQ9Ik03LjM2ODQyIDBMMCA3LjM2NDc5Ii8+Cjwvc3ZnPgo=);
  --jp-icon-notebook: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8ZyBjbGFzcz0ianAtbm90ZWJvb2staWNvbi1jb2xvciBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiNFRjZDMDAiPgogICAgPHBhdGggZD0iTTE4LjcgMy4zdjE1LjRIMy4zVjMuM2gxNS40bTEuNS0xLjVIMS44djE4LjNoMTguM2wuMS0xOC4zeiIvPgogICAgPHBhdGggZD0iTTE2LjUgMTYuNWwtNS40LTQuMy01LjYgNC4zdi0xMWgxMXoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-numbering: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjIiIGhlaWdodD0iMjIiIHZpZXdCb3g9IjAgMCAyOCAyOCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CgkJPHBhdGggZD0iTTQgMTlINlYxOS41SDVWMjAuNUg2VjIxSDRWMjJIN1YxOEg0VjE5Wk01IDEwSDZWNkg0VjdINVYxMFpNNCAxM0g1LjhMNCAxNS4xVjE2SDdWMTVINS4yTDcgMTIuOVYxMkg0VjEzWk05IDdWOUgyM1Y3SDlaTTkgMjFIMjNWMTlIOVYyMVpNOSAxNUgyM1YxM0g5VjE1WiIvPgoJPC9nPgo8L3N2Zz4K);
  --jp-icon-offline-bolt: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjE2Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTEyIDIuMDJjLTUuNTEgMC05Ljk4IDQuNDctOS45OCA5Ljk4czQuNDcgOS45OCA5Ljk4IDkuOTggOS45OC00LjQ3IDkuOTgtOS45OFMxNy41MSAyLjAyIDEyIDIuMDJ6TTExLjQ4IDIwdi02LjI2SDhMMTMgNHY2LjI2aDMuMzVMMTEuNDggMjB6Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-palette: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTE4IDEzVjIwSDRWNkg5LjAyQzkuMDcgNS4yOSA5LjI0IDQuNjIgOS41IDRINEMyLjkgNCAyIDQuOSAyIDZWMjBDMiAyMS4xIDIuOSAyMiA0IDIySDE4QzE5LjEgMjIgMjAgMjEuMSAyMCAyMFYxNUwxOCAxM1pNMTkuMyA4Ljg5QzE5Ljc0IDguMTkgMjAgNy4zOCAyMCA2LjVDMjAgNC4wMSAxNy45OSAyIDE1LjUgMkMxMy4wMSAyIDExIDQuMDEgMTEgNi41QzExIDguOTkgMTMuMDEgMTEgMTUuNDkgMTFDMTYuMzcgMTEgMTcuMTkgMTAuNzQgMTcuODggMTAuM0wyMSAxMy40MkwyMi40MiAxMkwxOS4zIDguODlaTTE1LjUgOUMxNC4xMiA5IDEzIDcuODggMTMgNi41QzEzIDUuMTIgMTQuMTIgNCAxNS41IDRDMTYuODggNCAxOCA1LjEyIDE4IDYuNUMxOCA3Ljg4IDE2Ljg4IDkgMTUuNSA5WiIvPgogICAgPHBhdGggZmlsbC1ydWxlPSJldmVub2RkIiBjbGlwLXJ1bGU9ImV2ZW5vZGQiIGQ9Ik00IDZIOS4wMTg5NEM5LjAwNjM5IDYuMTY1MDIgOSA2LjMzMTc2IDkgNi41QzkgOC44MTU3NyAxMC4yMTEgMTAuODQ4NyAxMi4wMzQzIDEySDlWMTRIMTZWMTIuOTgxMUMxNi41NzAzIDEyLjkzNzcgMTcuMTIgMTIuODIwNyAxNy42Mzk2IDEyLjYzOTZMMTggMTNWMjBINFY2Wk04IDhINlYxMEg4VjhaTTYgMTJIOFYxNEg2VjEyWk04IDE2SDZWMThIOFYxNlpNOSAxNkgxNlYxOEg5VjE2WiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-paste: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTE5IDJoLTQuMThDMTQuNC44NCAxMy4zIDAgMTIgMGMtMS4zIDAtMi40Ljg0LTIuODIgMkg1Yy0xLjEgMC0yIC45LTIgMnYxNmMwIDEuMS45IDIgMiAyaDE0YzEuMSAwIDItLjkgMi0yVjRjMC0xLjEtLjktMi0yLTJ6bS03IDBjLjU1IDAgMSAuNDUgMSAxcy0uNDUgMS0xIDEtMS0uNDUtMS0xIC40NS0xIDEtMXptNyAxOEg1VjRoMnYzaDEwVjRoMnYxNnoiLz4KICAgIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-pdf: url(data:image/svg+xml;base64,PHN2ZwogICB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyMiAyMiIgd2lkdGg9IjE2Ij4KICAgIDxwYXRoIHRyYW5zZm9ybT0icm90YXRlKDQ1KSIgY2xhc3M9ImpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iI0ZGMkEyQSIKICAgICAgIGQ9Im0gMjIuMzQ0MzY5LC0zLjAxNjM2NDIgaCA1LjYzODYwNCB2IDEuNTc5MjQzMyBoIC0zLjU0OTIyNyB2IDEuNTA4NjkyOTkgaCAzLjMzNzU3NiBWIDEuNjUwODE1NCBoIC0zLjMzNzU3NiB2IDMuNDM1MjYxMyBoIC0yLjA4OTM3NyB6IG0gLTcuMTM2NDQ0LDEuNTc5MjQzMyB2IDQuOTQzOTU0MyBoIDAuNzQ4OTIgcSAxLjI4MDc2MSwwIDEuOTUzNzAzLC0wLjYzNDk1MzUgMC42NzgzNjksLTAuNjM0OTUzNSAwLjY3ODM2OSwtMS44NDUxNjQxIDAsLTEuMjA0NzgzNTUgLTAuNjcyOTQyLC0xLjgzNDMxMDExIC0wLjY3Mjk0MiwtMC42Mjk1MjY1OSAtMS45NTkxMywtMC42Mjk1MjY1OSB6IG0gLTIuMDg5Mzc3LC0xLjU3OTI0MzMgaCAyLjIwMzM0MyBxIDEuODQ1MTY0LDAgMi43NDYwMzksMC4yNjU5MjA3IDAuOTA2MzAxLDAuMjYwNDkzNyAxLjU1MjEwOCwwLjg5MDAyMDMgMC41Njk4MywwLjU0ODEyMjMgMC44NDY2MDUsMS4yNjQ0ODAwNiAwLjI3Njc3NCwwLjcxNjM1NzgxIDAuMjc2Nzc0LDEuNjIyNjU4OTQgMCwwLjkxNzE1NTEgLTAuMjc2Nzc0LDEuNjM4OTM5OSAtMC4yNzY3NzUsMC43MTYzNTc4IC0wLjg0NjYwNSwxLjI2NDQ4IC0wLjY1MTIzNCwwLjYyOTUyNjYgLTEuNTYyOTYyLDAuODk1NDQ3MyAtMC45MTE3MjgsMC4yNjA0OTM3IC0yLjczNTE4NSwwLjI2MDQ5MzcgaCAtMi4yMDMzNDMgeiBtIC04LjE0NTg1NjUsMCBoIDMuNDY3ODIzIHEgMS41NDY2ODE2LDAgMi4zNzE1Nzg1LDAuNjg5MjIzIDAuODMwMzI0LDAuNjgzNzk2MSAwLjgzMDMyNCwxLjk1MzcwMzE0IDAsMS4yNzUzMzM5NyAtMC44MzAzMjQsMS45NjQ1NTcwNiBRIDkuOTg3MTk2MSwyLjI3NDkxNSA4LjQ0MDUxNDUsMi4yNzQ5MTUgSCA3LjA2MjA2ODQgViA1LjA4NjA3NjcgSCA0Ljk3MjY5MTUgWiBtIDIuMDg5Mzc2OSwxLjUxNDExOTkgdiAyLjI2MzAzOTQzIGggMS4xNTU5NDEgcSAwLjYwNzgxODgsMCAwLjkzODg2MjksLTAuMjkzMDU1NDcgMC4zMzEwNDQxLC0wLjI5ODQ4MjQxIDAuMzMxMDQ0MSwtMC44NDExNzc3MiAwLC0wLjU0MjY5NTMxIC0wLjMzMTA0NDEsLTAuODM1NzUwNzQgLTAuMzMxMDQ0MSwtMC4yOTMwNTU1IC0wLjkzODg2MjksLTAuMjkzMDU1NSB6IgovPgo8L3N2Zz4K);
  --jp-icon-python: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iLTEwIC0xMCAxMzEuMTYxMzYxNjk0MzM1OTQgMTMyLjM4ODk5OTkzODk2NDg0Ij4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjMzA2OTk4IiBkPSJNIDU0LjkxODc4NSw5LjE5Mjc0MjFlLTQgQyA1MC4zMzUxMzIsMC4wMjIyMTcyNyA0NS45NTc4NDYsMC40MTMxMzY5NyA0Mi4xMDYyODUsMS4wOTQ2NjkzIDMwLjc2MDA2OSwzLjA5OTE3MzEgMjguNzAwMDM2LDcuMjk0NzcxNCAyOC43MDAwMzUsMTUuMDMyMTY5IHYgMTAuMjE4NzUgaCAyNi44MTI1IHYgMy40MDYyNSBoIC0yNi44MTI1IC0xMC4wNjI1IGMgLTcuNzkyNDU5LDAgLTE0LjYxNTc1ODgsNC42ODM3MTcgLTE2Ljc0OTk5OTgsMTMuNTkzNzUgLTIuNDYxODE5OTgsMTAuMjEyOTY2IC0yLjU3MTAxNTA4LDE2LjU4NjAyMyAwLDI3LjI1IDEuOTA1OTI4Myw3LjkzNzg1MiA2LjQ1NzU0MzIsMTMuNTkzNzQ4IDE0LjI0OTk5OTgsMTMuNTkzNzUgaCA5LjIxODc1IHYgLTEyLjI1IGMgMCwtOC44NDk5MDIgNy42NTcxNDQsLTE2LjY1NjI0OCAxNi43NSwtMTYuNjU2MjUgaCAyNi43ODEyNSBjIDcuNDU0OTUxLDAgMTMuNDA2MjUzLC02LjEzODE2NCAxMy40MDYyNSwtMTMuNjI1IHYgLTI1LjUzMTI1IGMgMCwtNy4yNjYzMzg2IC02LjEyOTk4LC0xMi43MjQ3NzcxIC0xMy40MDYyNSwtMTMuOTM3NDk5NyBDIDY0LjI4MTU0OCwwLjMyNzk0Mzk3IDU5LjUwMjQzOCwtMC4wMjAzNzkwMyA1NC45MTg3ODUsOS4xOTI3NDIxZS00IFogbSAtMTQuNSw4LjIxODc1MDEyNTc5IGMgMi43Njk1NDcsMCA1LjAzMTI1LDIuMjk4NjQ1NiA1LjAzMTI1LDUuMTI0OTk5NiAtMmUtNiwyLjgxNjMzNiAtMi4yNjE3MDMsNS4wOTM3NSAtNS4wMzEyNSw1LjA5Mzc1IC0yLjc3OTQ3NiwtMWUtNiAtNS4wMzEyNSwtMi4yNzc0MTUgLTUuMDMxMjUsLTUuMDkzNzUgLTEwZS03LC0yLjgyNjM1MyAyLjI1MTc3NCwtNS4xMjQ5OTk2IDUuMDMxMjUsLTUuMTI0OTk5NiB6Ii8+CiAgPHBhdGggY2xhc3M9ImpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iI2ZmZDQzYiIgZD0ibSA4NS42Mzc1MzUsMjguNjU3MTY5IHYgMTEuOTA2MjUgYyAwLDkuMjMwNzU1IC03LjgyNTg5NSwxNi45OTk5OTkgLTE2Ljc1LDE3IGggLTI2Ljc4MTI1IGMgLTcuMzM1ODMzLDAgLTEzLjQwNjI0OSw2LjI3ODQ4MyAtMTMuNDA2MjUsMTMuNjI1IHYgMjUuNTMxMjQ3IGMgMCw3LjI2NjM0NCA2LjMxODU4OCwxMS41NDAzMjQgMTMuNDA2MjUsMTMuNjI1MDA0IDguNDg3MzMxLDIuNDk1NjEgMTYuNjI2MjM3LDIuOTQ2NjMgMjYuNzgxMjUsMCA2Ljc1MDE1NSwtMS45NTQzOSAxMy40MDYyNTMsLTUuODg3NjEgMTMuNDA2MjUsLTEzLjYyNTAwNCBWIDg2LjUwMDkxOSBoIC0yNi43ODEyNSB2IC0zLjQwNjI1IGggMjYuNzgxMjUgMTMuNDA2MjU0IGMgNy43OTI0NjEsMCAxMC42OTYyNTEsLTUuNDM1NDA4IDEzLjQwNjI0MSwtMTMuNTkzNzUgMi43OTkzMywtOC4zOTg4ODYgMi42ODAyMiwtMTYuNDc1Nzc2IDAsLTI3LjI1IC0xLjkyNTc4LC03Ljc1NzQ0MSAtNS42MDM4NywtMTMuNTkzNzUgLTEzLjQwNjI0MSwtMTMuNTkzNzUgeiBtIC0xNS4wNjI1LDY0LjY1NjI1IGMgMi43Nzk0NzgsM2UtNiA1LjAzMTI1LDIuMjc3NDE3IDUuMDMxMjUsNS4wOTM3NDcgLTJlLTYsMi44MjYzNTQgLTIuMjUxNzc1LDUuMTI1MDA0IC01LjAzMTI1LDUuMTI1MDA0IC0yLjc2OTU1LDAgLTUuMDMxMjUsLTIuMjk4NjUgLTUuMDMxMjUsLTUuMTI1MDA0IDJlLTYsLTIuODE2MzMgMi4yNjE2OTcsLTUuMDkzNzQ3IDUuMDMxMjUsLTUuMDkzNzQ3IHoiLz4KPC9zdmc+Cg==);
  --jp-icon-r-kernel: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1jb250cmFzdDMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjMjE5NkYzIiBkPSJNNC40IDIuNWMxLjItLjEgMi45LS4zIDQuOS0uMyAyLjUgMCA0LjEuNCA1LjIgMS4zIDEgLjcgMS41IDEuOSAxLjUgMy41IDAgMi0xLjQgMy41LTIuOSA0LjEgMS4yLjQgMS43IDEuNiAyLjIgMyAuNiAxLjkgMSAzLjkgMS4zIDQuNmgtMy44Yy0uMy0uNC0uOC0xLjctMS4yLTMuN3MtMS4yLTIuNi0yLjYtMi42aC0uOXY2LjRINC40VjIuNXptMy43IDYuOWgxLjRjMS45IDAgMi45LS45IDIuOS0yLjNzLTEtMi4zLTIuOC0yLjNjLS43IDAtMS4zIDAtMS42LjJ2NC41aC4xdi0uMXoiLz4KPC9zdmc+Cg==);
  --jp-icon-react: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMTUwIDE1MCA1NDEuOSAyOTUuMyI+CiAgPGcgY2xhc3M9ImpwLWljb24tYnJhbmQyIGpwLWljb24tc2VsZWN0YWJsZSIgZmlsbD0iIzYxREFGQiI+CiAgICA8cGF0aCBkPSJNNjY2LjMgMjk2LjVjMC0zMi41LTQwLjctNjMuMy0xMDMuMS04Mi40IDE0LjQtNjMuNiA4LTExNC4yLTIwLjItMTMwLjQtNi41LTMuOC0xNC4xLTUuNi0yMi40LTUuNnYyMi4zYzQuNiAwIDguMy45IDExLjQgMi42IDEzLjYgNy44IDE5LjUgMzcuNSAxNC45IDc1LjctMS4xIDkuNC0yLjkgMTkuMy01LjEgMjkuNC0xOS42LTQuOC00MS04LjUtNjMuNS0xMC45LTEzLjUtMTguNS0yNy41LTM1LjMtNDEuNi01MCAzMi42LTMwLjMgNjMuMi00Ni45IDg0LTQ2LjlWNzhjLTI3LjUgMC02My41IDE5LjYtOTkuOSA1My42LTM2LjQtMzMuOC03Mi40LTUzLjItOTkuOS01My4ydjIyLjNjMjAuNyAwIDUxLjQgMTYuNSA4NCA0Ni42LTE0IDE0LjctMjggMzEuNC00MS4zIDQ5LjktMjIuNiAyLjQtNDQgNi4xLTYzLjYgMTEtMi4zLTEwLTQtMTkuNy01LjItMjktNC43LTM4LjIgMS4xLTY3LjkgMTQuNi03NS44IDMtMS44IDYuOS0yLjYgMTEuNS0yLjZWNzguNWMtOC40IDAtMTYgMS44LTIyLjYgNS42LTI4LjEgMTYuMi0zNC40IDY2LjctMTkuOSAxMzAuMS02Mi4yIDE5LjItMTAyLjcgNDkuOS0xMDIuNyA4Mi4zIDAgMzIuNSA0MC43IDYzLjMgMTAzLjEgODIuNC0xNC40IDYzLjYtOCAxMTQuMiAyMC4yIDEzMC40IDYuNSAzLjggMTQuMSA1LjYgMjIuNSA1LjYgMjcuNSAwIDYzLjUtMTkuNiA5OS45LTUzLjYgMzYuNCAzMy44IDcyLjQgNTMuMiA5OS45IDUzLjIgOC40IDAgMTYtMS44IDIyLjYtNS42IDI4LjEtMTYuMiAzNC40LTY2LjcgMTkuOS0xMzAuMSA2Mi0xOS4xIDEwMi41LTQ5LjkgMTAyLjUtODIuM3ptLTEzMC4yLTY2LjdjLTMuNyAxMi45LTguMyAyNi4yLTEzLjUgMzkuNS00LjEtOC04LjQtMTYtMTMuMS0yNC00LjYtOC05LjUtMTUuOC0xNC40LTIzLjQgMTQuMiAyLjEgMjcuOSA0LjcgNDEgNy45em0tNDUuOCAxMDYuNWMtNy44IDEzLjUtMTUuOCAyNi4zLTI0LjEgMzguMi0xNC45IDEuMy0zMCAyLTQ1LjIgMi0xNS4xIDAtMzAuMi0uNy00NS0xLjktOC4zLTExLjktMTYuNC0yNC42LTI0LjItMzgtNy42LTEzLjEtMTQuNS0yNi40LTIwLjgtMzkuOCA2LjItMTMuNCAxMy4yLTI2LjggMjAuNy0zOS45IDcuOC0xMy41IDE1LjgtMjYuMyAyNC4xLTM4LjIgMTQuOS0xLjMgMzAtMiA0NS4yLTIgMTUuMSAwIDMwLjIuNyA0NSAxLjkgOC4zIDExLjkgMTYuNCAyNC42IDI0LjIgMzggNy42IDEzLjEgMTQuNSAyNi40IDIwLjggMzkuOC02LjMgMTMuNC0xMy4yIDI2LjgtMjAuNyAzOS45em0zMi4zLTEzYzUuNCAxMy40IDEwIDI2LjggMTMuOCAzOS44LTEzLjEgMy4yLTI2LjkgNS45LTQxLjIgOCA0LjktNy43IDkuOC0xNS42IDE0LjQtMjMuNyA0LjYtOCA4LjktMTYuMSAxMy0yNC4xek00MjEuMiA0MzBjLTkuMy05LjYtMTguNi0yMC4zLTI3LjgtMzIgOSAuNCAxOC4yLjcgMjcuNS43IDkuNCAwIDE4LjctLjIgMjcuOC0uNy05IDExLjctMTguMyAyMi40LTI3LjUgMzJ6bS03NC40LTU4LjljLTE0LjItMi4xLTI3LjktNC43LTQxLTcuOSAzLjctMTIuOSA4LjMtMjYuMiAxMy41LTM5LjUgNC4xIDggOC40IDE2IDEzLjEgMjQgNC43IDggOS41IDE1LjggMTQuNCAyMy40ek00MjAuNyAxNjNjOS4zIDkuNiAxOC42IDIwLjMgMjcuOCAzMi05LS40LTE4LjItLjctMjcuNS0uNy05LjQgMC0xOC43LjItMjcuOC43IDktMTEuNyAxOC4zLTIyLjQgMjcuNS0zMnptLTc0IDU4LjljLTQuOSA3LjctOS44IDE1LjYtMTQuNCAyMy43LTQuNiA4LTguOSAxNi0xMyAyNC01LjQtMTMuNC0xMC0yNi44LTEzLjgtMzkuOCAxMy4xLTMuMSAyNi45LTUuOCA0MS4yLTcuOXptLTkwLjUgMTI1LjJjLTM1LjQtMTUuMS01OC4zLTM0LjktNTguMy01MC42IDAtMTUuNyAyMi45LTM1LjYgNTguMy01MC42IDguNi0zLjcgMTgtNyAyNy43LTEwLjEgNS43IDE5LjYgMTMuMiA0MCAyMi41IDYwLjktOS4yIDIwLjgtMTYuNiA0MS4xLTIyLjIgNjAuNi05LjktMy4xLTE5LjMtNi41LTI4LTEwLjJ6TTMxMCA0OTBjLTEzLjYtNy44LTE5LjUtMzcuNS0xNC45LTc1LjcgMS4xLTkuNCAyLjktMTkuMyA1LjEtMjkuNCAxOS42IDQuOCA0MSA4LjUgNjMuNSAxMC45IDEzLjUgMTguNSAyNy41IDM1LjMgNDEuNiA1MC0zMi42IDMwLjMtNjMuMiA0Ni45LTg0IDQ2LjktNC41LS4xLTguMy0xLTExLjMtMi43em0yMzcuMi03Ni4yYzQuNyAzOC4yLTEuMSA2Ny45LTE0LjYgNzUuOC0zIDEuOC02LjkgMi42LTExLjUgMi42LTIwLjcgMC01MS40LTE2LjUtODQtNDYuNiAxNC0xNC43IDI4LTMxLjQgNDEuMy00OS45IDIyLjYtMi40IDQ0LTYuMSA2My42LTExIDIuMyAxMC4xIDQuMSAxOS44IDUuMiAyOS4xem0zOC41LTY2LjdjLTguNiAzLjctMTggNy0yNy43IDEwLjEtNS43LTE5LjYtMTMuMi00MC0yMi41LTYwLjkgOS4yLTIwLjggMTYuNi00MS4xIDIyLjItNjAuNiA5LjkgMy4xIDE5LjMgNi41IDI4LjEgMTAuMiAzNS40IDE1LjEgNTguMyAzNC45IDU4LjMgNTAuNi0uMSAxNS43LTIzIDM1LjYtNTguNCA1MC42ek0zMjAuOCA3OC40eiIvPgogICAgPGNpcmNsZSBjeD0iNDIwLjkiIGN5PSIyOTYuNSIgcj0iNDUuNyIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-redo: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjE2Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgICA8cGF0aCBkPSJNMCAwaDI0djI0SDB6IiBmaWxsPSJub25lIi8+PHBhdGggZD0iTTE4LjQgMTAuNkMxNi41NSA4Ljk5IDE0LjE1IDggMTEuNSA4Yy00LjY1IDAtOC41OCAzLjAzLTkuOTYgNy4yMkwzLjkgMTZjMS4wNS0zLjE5IDQuMDUtNS41IDcuNi01LjUgMS45NSAwIDMuNzMuNzIgNS4xMiAxLjg4TDEzIDE2aDlWN2wtMy42IDMuNnoiLz4KICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-refresh: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDE4IDE4Ij4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTkgMTMuNWMtMi40OSAwLTQuNS0yLjAxLTQuNS00LjVTNi41MSA0LjUgOSA0LjVjMS4yNCAwIDIuMzYuNTIgMy4xNyAxLjMzTDEwIDhoNVYzbC0xLjc2IDEuNzZDMTIuMTUgMy42OCAxMC42NiAzIDkgMyA1LjY5IDMgMy4wMSA1LjY5IDMuMDEgOVM1LjY5IDE1IDkgMTVjMi45NyAwIDUuNDMtMi4xNiA1LjktNWgtMS41MmMtLjQ2IDItMi4yNCAzLjUtNC4zOCAzLjV6Ii8+CiAgICA8L2c+Cjwvc3ZnPgo=);
  --jp-icon-regex: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwIDIwIj4KICA8ZyBjbGFzcz0ianAtaWNvbjIiIGZpbGw9IiM0MTQxNDEiPgogICAgPHJlY3QgeD0iMiIgeT0iMiIgd2lkdGg9IjE2IiBoZWlnaHQ9IjE2Ii8+CiAgPC9nPgoKICA8ZyBjbGFzcz0ianAtaWNvbi1hY2NlbnQyIiBmaWxsPSIjRkZGIj4KICAgIDxjaXJjbGUgY2xhc3M9InN0MiIgY3g9IjUuNSIgY3k9IjE0LjUiIHI9IjEuNSIvPgogICAgPHJlY3QgeD0iMTIiIHk9IjQiIGNsYXNzPSJzdDIiIHdpZHRoPSIxIiBoZWlnaHQ9IjgiLz4KICAgIDxyZWN0IHg9IjguNSIgeT0iNy41IiB0cmFuc2Zvcm09Im1hdHJpeCgwLjg2NiAtMC41IDAuNSAwLjg2NiAtMi4zMjU1IDcuMzIxOSkiIGNsYXNzPSJzdDIiIHdpZHRoPSI4IiBoZWlnaHQ9IjEiLz4KICAgIDxyZWN0IHg9IjEyIiB5PSI0IiB0cmFuc2Zvcm09Im1hdHJpeCgwLjUgLTAuODY2IDAuODY2IDAuNSAtMC42Nzc5IDE0LjgyNTIpIiBjbGFzcz0ic3QyIiB3aWR0aD0iMSIgaGVpZ2h0PSI4Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-run: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTggNXYxNGwxMS03eiIvPgogICAgPC9nPgo8L3N2Zz4K);
  --jp-icon-running: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDUxMiA1MTIiPgogIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICA8cGF0aCBkPSJNMjU2IDhDMTE5IDggOCAxMTkgOCAyNTZzMTExIDI0OCAyNDggMjQ4IDI0OC0xMTEgMjQ4LTI0OFMzOTMgOCAyNTYgOHptOTYgMzI4YzAgOC44LTcuMiAxNi0xNiAxNkgxNzZjLTguOCAwLTE2LTcuMi0xNi0xNlYxNzZjMC04LjggNy4yLTE2IDE2LTE2aDE2MGM4LjggMCAxNiA3LjIgMTYgMTZ2MTYweiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-save: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTE3IDNINWMtMS4xMSAwLTIgLjktMiAydjE0YzAgMS4xLjg5IDIgMiAyaDE0YzEuMSAwIDItLjkgMi0yVjdsLTQtNHptLTUgMTZjLTEuNjYgMC0zLTEuMzQtMy0zczEuMzQtMyAzLTMgMyAxLjM0IDMgMy0xLjM0IDMtMyAzem0zLTEwSDVWNWgxMHY0eiIvPgogICAgPC9nPgo8L3N2Zz4K);
  --jp-icon-search: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMTggMTgiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTEyLjEsMTAuOWgtMC43bC0wLjItMC4yYzAuOC0wLjksMS4zLTIuMiwxLjMtMy41YzAtMy0yLjQtNS40LTUuNC01LjRTMS44LDQuMiwxLjgsNy4xczIuNCw1LjQsNS40LDUuNCBjMS4zLDAsMi41LTAuNSwzLjUtMS4zbDAuMiwwLjJ2MC43bDQuMSw0LjFsMS4yLTEuMkwxMi4xLDEwLjl6IE03LjEsMTAuOWMtMi4xLDAtMy43LTEuNy0zLjctMy43czEuNy0zLjcsMy43LTMuN3MzLjcsMS43LDMuNywzLjcgUzkuMiwxMC45LDcuMSwxMC45eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-settings: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIiBkPSJNMTkuNDMgMTIuOThjLjA0LS4zMi4wNy0uNjQuMDctLjk4cy0uMDMtLjY2LS4wNy0uOThsMi4xMS0xLjY1Yy4xOS0uMTUuMjQtLjQyLjEyLS42NGwtMi0zLjQ2Yy0uMTItLjIyLS4zOS0uMy0uNjEtLjIybC0yLjQ5IDFjLS41Mi0uNC0xLjA4LS43My0xLjY5LS45OGwtLjM4LTIuNjVBLjQ4OC40ODggMCAwMDE0IDJoLTRjLS4yNSAwLS40Ni4xOC0uNDkuNDJsLS4zOCAyLjY1Yy0uNjEuMjUtMS4xNy41OS0xLjY5Ljk4bC0yLjQ5LTFjLS4yMy0uMDktLjQ5IDAtLjYxLjIybC0yIDMuNDZjLS4xMy4yMi0uMDcuNDkuMTIuNjRsMi4xMSAxLjY1Yy0uMDQuMzItLjA3LjY1LS4wNy45OHMuMDMuNjYuMDcuOThsLTIuMTEgMS42NWMtLjE5LjE1LS4yNC40Mi0uMTIuNjRsMiAzLjQ2Yy4xMi4yMi4zOS4zLjYxLjIybDIuNDktMWMuNTIuNCAxLjA4LjczIDEuNjkuOThsLjM4IDIuNjVjLjAzLjI0LjI0LjQyLjQ5LjQyaDRjLjI1IDAgLjQ2LS4xOC40OS0uNDJsLjM4LTIuNjVjLjYxLS4yNSAxLjE3LS41OSAxLjY5LS45OGwyLjQ5IDFjLjIzLjA5LjQ5IDAgLjYxLS4yMmwyLTMuNDZjLjEyLS4yMi4wNy0uNDktLjEyLS42NGwtMi4xMS0xLjY1ek0xMiAxNS41Yy0xLjkzIDAtMy41LTEuNTctMy41LTMuNXMxLjU3LTMuNSAzLjUtMy41IDMuNSAxLjU3IDMuNSAzLjUtMS41NyAzLjUtMy41IDMuNXoiLz4KPC9zdmc+Cg==);
  --jp-icon-share: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTSAxOCAyIEMgMTYuMzU0OTkgMiAxNSAzLjM1NDk5MDQgMTUgNSBDIDE1IDUuMTkwOTUyOSAxNS4wMjE3OTEgNS4zNzcxMjI0IDE1LjA1NjY0MSA1LjU1ODU5MzggTCA3LjkyMTg3NSA5LjcyMDcwMzEgQyA3LjM5ODUzOTkgOS4yNzc4NTM5IDYuNzMyMDc3MSA5IDYgOSBDIDQuMzU0OTkwNCA5IDMgMTAuMzU0OTkgMyAxMiBDIDMgMTMuNjQ1MDEgNC4zNTQ5OTA0IDE1IDYgMTUgQyA2LjczMjA3NzEgMTUgNy4zOTg1Mzk5IDE0LjcyMjE0NiA3LjkyMTg3NSAxNC4yNzkyOTcgTCAxNS4wNTY2NDEgMTguNDM5NDUzIEMgMTUuMDIxNTU1IDE4LjYyMTUxNCAxNSAxOC44MDgzODYgMTUgMTkgQyAxNSAyMC42NDUwMSAxNi4zNTQ5OSAyMiAxOCAyMiBDIDE5LjY0NTAxIDIyIDIxIDIwLjY0NTAxIDIxIDE5IEMgMjEgMTcuMzU0OTkgMTkuNjQ1MDEgMTYgMTggMTYgQyAxNy4yNjc0OCAxNiAxNi42MDE1OTMgMTYuMjc5MzI4IDE2LjA3ODEyNSAxNi43MjI2NTYgTCA4Ljk0MzM1OTQgMTIuNTU4NTk0IEMgOC45NzgyMDk1IDEyLjM3NzEyMiA5IDEyLjE5MDk1MyA5IDEyIEMgOSAxMS44MDkwNDcgOC45NzgyMDk1IDExLjYyMjg3OCA4Ljk0MzM1OTQgMTEuNDQxNDA2IEwgMTYuMDc4MTI1IDcuMjc5Mjk2OSBDIDE2LjYwMTQ2IDcuNzIyMTQ2MSAxNy4yNjc5MjMgOCAxOCA4IEMgMTkuNjQ1MDEgOCAyMSA2LjY0NTAwOTYgMjEgNSBDIDIxIDMuMzU0OTkwNCAxOS42NDUwMSAyIDE4IDIgeiBNIDE4IDQgQyAxOC41NjQxMjkgNCAxOSA0LjQzNTg3MDYgMTkgNSBDIDE5IDUuNTY0MTI5NCAxOC41NjQxMjkgNiAxOCA2IEMgMTcuNDM1ODcxIDYgMTcgNS41NjQxMjk0IDE3IDUgQyAxNyA0LjQzNTg3MDYgMTcuNDM1ODcxIDQgMTggNCB6IE0gNiAxMSBDIDYuNTY0MTI5NCAxMSA3IDExLjQzNTg3MSA3IDEyIEMgNyAxMi41NjQxMjkgNi41NjQxMjk0IDEzIDYgMTMgQyA1LjQzNTg3MDYgMTMgNSAxMi41NjQxMjkgNSAxMiBDIDUgMTEuNDM1ODcxIDUuNDM1ODcwNiAxMSA2IDExIHogTSAxOCAxOCBDIDE4LjU2NDEyOSAxOCAxOSAxOC40MzU4NzEgMTkgMTkgQyAxOSAxOS41NjQxMjkgMTguNTY0MTI5IDIwIDE4IDIwIEMgMTcuNDM1ODcxIDIwIDE3IDE5LjU2NDEyOSAxNyAxOSBDIDE3IDE4LjQzNTg3MSAxNy40MzU4NzEgMTggMTggMTggeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-spreadsheet: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8cGF0aCBjbGFzcz0ianAtaWNvbi1jb250cmFzdDEganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNENBRjUwIiBkPSJNMi4yIDIuMnYxNy42aDE3LjZWMi4ySDIuMnptMTUuNCA3LjdoLTUuNVY0LjRoNS41djUuNXpNOS45IDQuNHY1LjVINC40VjQuNGg1LjV6bS01LjUgNy43aDUuNXY1LjVINC40di01LjV6bTcuNyA1LjV2LTUuNWg1LjV2NS41aC01LjV6Ii8+Cjwvc3ZnPgo=);
  --jp-icon-stop: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTAgMGgyNHYyNEgweiIgZmlsbD0ibm9uZSIvPgogICAgICAgIDxwYXRoIGQ9Ik02IDZoMTJ2MTJINnoiLz4KICAgIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-tab: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTIxIDNIM2MtMS4xIDAtMiAuOS0yIDJ2MTRjMCAxLjEuOSAyIDIgMmgxOGMxLjEgMCAyLS45IDItMlY1YzAtMS4xLS45LTItMi0yem0wIDE2SDNWNWgxMHY0aDh2MTB6Ii8+CiAgPC9nPgo8L3N2Zz4K);
  --jp-icon-table-rows: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTAgMGgyNHYyNEgweiIgZmlsbD0ibm9uZSIvPgogICAgICAgIDxwYXRoIGQ9Ik0yMSw4SDNWNGgxOFY4eiBNMjEsMTBIM3Y0aDE4VjEweiBNMjEsMTZIM3Y0aDE4VjE2eiIvPgogICAgPC9nPgo8L3N2Zz4K);
  --jp-icon-tag: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjgiIGhlaWdodD0iMjgiIHZpZXdCb3g9IjAgMCA0MyAyOCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KCTxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CgkJPHBhdGggZD0iTTI4LjgzMzIgMTIuMzM0TDMyLjk5OTggMTYuNTAwN0wzNy4xNjY1IDEyLjMzNEgyOC44MzMyWiIvPgoJCTxwYXRoIGQ9Ik0xNi4yMDk1IDIxLjYxMDRDMTUuNjg3MyAyMi4xMjk5IDE0Ljg0NDMgMjIuMTI5OSAxNC4zMjQ4IDIxLjYxMDRMNi45ODI5IDE0LjcyNDVDNi41NzI0IDE0LjMzOTQgNi4wODMxMyAxMy42MDk4IDYuMDQ3ODYgMTMuMDQ4MkM1Ljk1MzQ3IDExLjUyODggNi4wMjAwMiA4LjYxOTQ0IDYuMDY2MjEgNy4wNzY5NUM2LjA4MjgxIDYuNTE0NzcgNi41NTU0OCA2LjA0MzQ3IDcuMTE4MDQgNi4wMzA1NUM5LjA4ODYzIDUuOTg0NzMgMTMuMjYzOCA1LjkzNTc5IDEzLjY1MTggNi4zMjQyNUwyMS43MzY5IDEzLjYzOUMyMi4yNTYgMTQuMTU4NSAyMS43ODUxIDE1LjQ3MjQgMjEuMjYyIDE1Ljk5NDZMMTYuMjA5NSAyMS42MTA0Wk05Ljc3NTg1IDguMjY1QzkuMzM1NTEgNy44MjU2NiA4LjYyMzUxIDcuODI1NjYgOC4xODI4IDguMjY1QzcuNzQzNDYgOC43MDU3MSA3Ljc0MzQ2IDkuNDE3MzMgOC4xODI4IDkuODU2NjdDOC42MjM4MiAxMC4yOTY0IDkuMzM1ODIgMTAuMjk2NCA5Ljc3NTg1IDkuODU2NjdDMTAuMjE1NiA5LjQxNzMzIDEwLjIxNTYgOC43MDUzMyA5Ljc3NTg1IDguMjY1WiIvPgoJPC9nPgo8L3N2Zz4K);
  --jp-icon-terminal: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0IiA+CiAgICA8cmVjdCBjbGFzcz0ianAtdGVybWluYWwtaWNvbi1iYWNrZ3JvdW5kLWNvbG9yIGpwLWljb24tc2VsZWN0YWJsZSIgd2lkdGg9IjIwIiBoZWlnaHQ9IjIwIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyIDIpIiBmaWxsPSIjMzMzMzMzIi8+CiAgICA8cGF0aCBjbGFzcz0ianAtdGVybWluYWwtaWNvbi1jb2xvciBqcC1pY29uLXNlbGVjdGFibGUtaW52ZXJzZSIgZD0iTTUuMDU2NjQgOC43NjE3MkM1LjA1NjY0IDguNTk3NjYgNS4wMzEyNSA4LjQ1MzEyIDQuOTgwNDcgOC4zMjgxMkM0LjkzMzU5IDguMTk5MjIgNC44NTU0NyA4LjA4MjAzIDQuNzQ2MDkgNy45NzY1NkM0LjY0MDYyIDcuODcxMDkgNC41IDcuNzc1MzkgNC4zMjQyMiA3LjY4OTQ1QzQuMTUyMzQgNy41OTk2MSAzLjk0MzM2IDcuNTExNzIgMy42OTcyNyA3LjQyNTc4QzMuMzAyNzMgNy4yODUxNiAyLjk0MzM2IDcuMTM2NzIgMi42MTkxNCA2Ljk4MDQ3QzIuMjk0OTIgNi44MjQyMiAyLjAxNzU4IDYuNjQyNTggMS43ODcxMSA2LjQzNTU1QzEuNTYwNTUgNi4yMjg1MiAxLjM4NDc3IDUuOTg4MjggMS4yNTk3NyA1LjcxNDg0QzEuMTM0NzcgNS40Mzc1IDEuMDcyMjcgNS4xMDkzOCAxLjA3MjI3IDQuNzMwNDdDMS4wNzIyNyA0LjM5ODQ0IDEuMTI4OTEgNC4wOTU3IDEuMjQyMTkgMy44MjIyN0MxLjM1NTQ3IDMuNTQ0OTIgMS41MTU2MiAzLjMwNDY5IDEuNzIyNjYgMy4xMDE1NkMxLjkyOTY5IDIuODk4NDQgMi4xNzk2OSAyLjczNDM3IDIuNDcyNjYgMi42MDkzOEMyLjc2NTYyIDIuNDg0MzggMy4wOTE4IDIuNDA0MyAzLjQ1MTE3IDIuMzY5MTRWMS4xMDkzOEg0LjM4ODY3VjIuMzgwODZDNC43NDAyMyAyLjQyNzczIDUuMDU2NjQgMi41MjM0NCA1LjMzNzg5IDIuNjY3OTdDNS42MTkxNCAyLjgxMjUgNS44NTc0MiAzLjAwMTk1IDYuMDUyNzMgMy4yMzYzM0M2LjI1MTk1IDMuNDY2OCA2LjQwNDMgMy43NDAyMyA2LjUwOTc3IDQuMDU2NjRDNi42MTkxNCA0LjM2OTE0IDYuNjczODMgNC43MjA3IDYuNjczODMgNS4xMTEzM0g1LjA0NDkyQzUuMDQ0OTIgNC42Mzg2NyA0LjkzNzUgNC4yODEyNSA0LjcyMjY2IDQuMDM5MDZDNC41MDc4MSAzLjc5Mjk3IDQuMjE2OCAzLjY2OTkyIDMuODQ5NjEgMy42Njk5MkMzLjY1MDM5IDMuNjY5OTIgMy40NzY1NiAzLjY5NzI3IDMuMzI4MTIgMy43NTE5NUMzLjE4MzU5IDMuODAyNzMgMy4wNjQ0NSAzLjg3Njk1IDIuOTcwNyAzLjk3NDYxQzIuODc2OTUgNC4wNjgzNiAyLjgwNjY0IDQuMTc5NjkgMi43NTk3NyA0LjMwODU5QzIuNzE2OCA0LjQzNzUgMi42OTUzMSA0LjU3ODEyIDIuNjk1MzEgNC43MzA0N0MyLjY5NTMxIDQuODgyODEgMi43MTY4IDUuMDE5NTMgMi43NTk3NyA1LjE0MDYyQzIuODA2NjQgNS4yNTc4MSAyLjg4MjgxIDUuMzY3MTkgMi45ODgyOCA1LjQ2ODc1QzMuMDk3NjYgNS41NzAzMSAzLjI0MDIzIDUuNjY3OTcgMy40MTYwMiA1Ljc2MTcyQzMuNTkxOCA1Ljg1MTU2IDMuODEwNTUgNS45NDMzNiA0LjA3MjI3IDYuMDM3MTFDNC40NjY4IDYuMTg1NTUgNC44MjQyMiA2LjMzOTg0IDUuMTQ0NTMgNi41QzUuNDY0ODQgNi42NTYyNSA1LjczODI4IDYuODM5ODQgNS45NjQ4NCA3LjA1MDc4QzYuMTk1MzEgNy4yNTc4MSA2LjM3MTA5IDcuNSA2LjQ5MjE5IDcuNzc3MzRDNi42MTcxOSA4LjA1MDc4IDYuNjc5NjkgOC4zNzUgNi42Nzk2OSA4Ljc1QzYuNjc5NjkgOS4wOTM3NSA2LjYyMzA1IDkuNDA0MyA2LjUwOTc3IDkuNjgxNjRDNi4zOTY0OCA5Ljk1NTA4IDYuMjM0MzggMTAuMTkxNCA2LjAyMzQ0IDEwLjM5MDZDNS44MTI1IDEwLjU4OTggNS41NTg1OSAxMC43NSA1LjI2MTcyIDEwLjg3MTFDNC45NjQ4NCAxMC45ODgzIDQuNjMyODEgMTEuMDY0NSA0LjI2NTYyIDExLjA5OTZWMTIuMjQ4SDMuMzMzOThWMTEuMDk5NkMzLjAwMTk1IDExLjA2ODQgMi42Nzk2OSAxMC45OTYxIDIuMzY3MTkgMTAuODgyOEMyLjA1NDY5IDEwLjc2NTYgMS43NzczNCAxMC41OTc3IDEuNTM1MTYgMTAuMzc4OUMxLjI5Njg4IDEwLjE2MDIgMS4xMDU0NyA5Ljg4NDc3IDAuOTYwOTM4IDkuNTUyNzNDMC44MTY0MDYgOS4yMTY4IDAuNzQ0MTQxIDguODE0NDUgMC43NDQxNDEgOC4zNDU3SDIuMzc4OTFDMi4zNzg5MSA4LjYyNjk1IDIuNDE5OTIgOC44NjMyOCAyLjUwMTk1IDkuMDU0NjlDMi41ODM5OCA5LjI0MjE5IDIuNjg5NDUgOS4zOTI1OCAyLjgxODM2IDkuNTA1ODZDMi45NTExNyA5LjYxNTIzIDMuMTAxNTYgOS42OTMzNiAzLjI2OTUzIDkuNzQwMjNDMy40Mzc1IDkuNzg3MTEgMy42MDkzOCA5LjgxMDU1IDMuNzg1MTYgOS44MTA1NUM0LjIwMzEyIDkuODEwNTUgNC41MTk1MyA5LjcxMjg5IDQuNzM0MzggOS41MTc1OEM0Ljk0OTIyIDkuMzIyMjcgNS4wNTY2NCA5LjA3MDMxIDUuMDU2NjQgOC43NjE3MlpNMTMuNDE4IDEyLjI3MTVIOC4wNzQyMlYxMUgxMy40MThWMTIuMjcxNVoiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDMuOTUyNjQgNikiIGZpbGw9IndoaXRlIi8+Cjwvc3ZnPgo=);
  --jp-icon-text-editor: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8cGF0aCBjbGFzcz0ianAtdGV4dC1lZGl0b3ItaWNvbi1jb2xvciBqcC1pY29uLXNlbGVjdGFibGUiIGZpbGw9IiM2MTYxNjEiIGQ9Ik0xNSAxNUgzdjJoMTJ2LTJ6bTAtOEgzdjJoMTJWN3pNMyAxM2gxOHYtMkgzdjJ6bTAgOGgxOHYtMkgzdjJ6TTMgM3YyaDE4VjNIM3oiLz4KPC9zdmc+Cg==);
  --jp-icon-toc: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij4KICA8ZyBjbGFzcz0ianAtaWNvbjMganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjNjE2MTYxIj4KICAgIDxwYXRoIGQ9Ik03LDVIMjFWN0g3VjVNNywxM1YxMUgyMVYxM0g3TTQsNC41QTEuNSwxLjUgMCAwLDEgNS41LDZBMS41LDEuNSAwIDAsMSA0LDcuNUExLjUsMS41IDAgMCwxIDIuNSw2QTEuNSwxLjUgMCAwLDEgNCw0LjVNNCwxMC41QTEuNSwxLjUgMCAwLDEgNS41LDEyQTEuNSwxLjUgMCAwLDEgNCwxMy41QTEuNSwxLjUgMCAwLDEgMi41LDEyQTEuNSwxLjUgMCAwLDEgNCwxMC41TTcsMTlWMTdIMjFWMTlIN000LDE2LjVBMS41LDEuNSAwIDAsMSA1LjUsMThBMS41LDEuNSAwIDAsMSA0LDE5LjVBMS41LDEuNSAwIDAsMSAyLjUsMThBMS41LDEuNSAwIDAsMSA0LDE2LjVaIiAvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-tree-view: url(data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICAgIDxnIGNsYXNzPSJqcC1pY29uMyIgZmlsbD0iIzYxNjE2MSI+CiAgICAgICAgPHBhdGggZD0iTTAgMGgyNHYyNEgweiIgZmlsbD0ibm9uZSIvPgogICAgICAgIDxwYXRoIGQ9Ik0yMiAxMVYzaC03djNIOVYzSDJ2OGg3VjhoMnYxMGg0djNoN3YtOGgtN3YzaC0yVjhoMnYzeiIvPgogICAgPC9nPgo8L3N2Zz4K);
  --jp-icon-trusted: url(data:image/svg+xml;base64,PHN2ZyBmaWxsPSJub25lIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDI0IDI1Ij4KICAgIDxwYXRoIGNsYXNzPSJqcC1pY29uMiIgc3Ryb2tlPSIjMzMzMzMzIiBzdHJva2Utd2lkdGg9IjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIgMykiIGQ9Ik0xLjg2MDk0IDExLjQ0MDlDMC44MjY0NDggOC43NzAyNyAwLjg2Mzc3OSA2LjA1NzY0IDEuMjQ5MDcgNC4xOTkzMkMyLjQ4MjA2IDMuOTMzNDcgNC4wODA2OCAzLjQwMzQ3IDUuNjAxMDIgMi44NDQ5QzcuMjM1NDkgMi4yNDQ0IDguODU2NjYgMS41ODE1IDkuOTg3NiAxLjA5NTM5QzExLjA1OTcgMS41ODM0MSAxMi42MDk0IDIuMjQ0NCAxNC4yMTggMi44NDMzOUMxNS43NTAzIDMuNDEzOTQgMTcuMzk5NSAzLjk1MjU4IDE4Ljc1MzkgNC4yMTM4NUMxOS4xMzY0IDYuMDcxNzcgMTkuMTcwOSA4Ljc3NzIyIDE4LjEzOSAxMS40NDA5QzE3LjAzMDMgMTQuMzAzMiAxNC42NjY4IDE3LjE4NDQgOS45OTk5OSAxOC45MzU0QzUuMzMzMiAxNy4xODQ0IDIuOTY5NjggMTQuMzAzMiAxLjg2MDk0IDExLjQ0MDlaIi8+CiAgICA8cGF0aCBjbGFzcz0ianAtaWNvbjIiIGZpbGw9IiMzMzMzMzMiIHN0cm9rZT0iIzMzMzMzMyIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoOCA5Ljg2NzE5KSIgZD0iTTIuODYwMTUgNC44NjUzNUwwLjcyNjU0OSAyLjk5OTU5TDAgMy42MzA0NUwyLjg2MDE1IDYuMTMxNTdMOCAwLjYzMDg3Mkw3LjI3ODU3IDBMMi44NjAxNSA0Ljg2NTM1WiIvPgo8L3N2Zz4K);
  --jp-icon-undo: url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMjQgMjQiIHdpZHRoPSIxNiIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTEyLjUgOGMtMi42NSAwLTUuMDUuOTktNi45IDIuNkwyIDd2OWg5bC0zLjYyLTMuNjJjMS4zOS0xLjE2IDMuMTYtMS44OCA1LjEyLTEuODggMy41NCAwIDYuNTUgMi4zMSA3LjYgNS41bDIuMzctLjc4QzIxLjA4IDExLjAzIDE3LjE1IDggMTIuNSA4eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-user: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTYiIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KICA8ZyBjbGFzcz0ianAtaWNvbjMiIGZpbGw9IiM2MTYxNjEiPgogICAgPHBhdGggZD0iTTE2IDdhNCA0IDAgMTEtOCAwIDQgNCAwIDAxOCAwek0xMiAxNGE3IDcgMCAwMC03IDdoMTRhNyA3IDAgMDAtNy03eiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-users: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZlcnNpb249IjEuMSIgdmlld0JveD0iMCAwIDM2IDI0IiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciPgogPGcgY2xhc3M9ImpwLWljb24zIiB0cmFuc2Zvcm09Im1hdHJpeCgxLjczMjcgMCAwIDEuNzMyNyAtMy42MjgyIC4wOTk1NzcpIiBmaWxsPSIjNjE2MTYxIj4KICA8cGF0aCB0cmFuc2Zvcm09Im1hdHJpeCgxLjUsMCwwLDEuNSwwLC02KSIgZD0ibTEyLjE4NiA3LjUwOThjLTEuMDUzNSAwLTEuOTc1NyAwLjU2NjUtMi40Nzg1IDEuNDEwMiAwLjc1MDYxIDAuMzEyNzcgMS4zOTc0IDAuODI2NDggMS44NzMgMS40NzI3aDMuNDg2M2MwLTEuNTkyLTEuMjg4OS0yLjg4MjgtMi44ODA5LTIuODgyOHoiLz4KICA8cGF0aCBkPSJtMjAuNDY1IDIuMzg5NWEyLjE4ODUgMi4xODg1IDAgMCAxLTIuMTg4NCAyLjE4ODUgMi4xODg1IDIuMTg4NSAwIDAgMS0yLjE4ODUtMi4xODg1IDIuMTg4NSAyLjE4ODUgMCAwIDEgMi4xODg1LTIuMTg4NSAyLjE4ODUgMi4xODg1IDAgMCAxIDIuMTg4NCAyLjE4ODV6Ii8+CiAgPHBhdGggdHJhbnNmb3JtPSJtYXRyaXgoMS41LDAsMCwxLjUsMCwtNikiIGQ9Im0zLjU4OTggOC40MjE5Yy0xLjExMjYgMC0yLjAxMzcgMC45MDExMS0yLjAxMzcgMi4wMTM3aDIuODE0NWMwLjI2Nzk3LTAuMzczMDkgMC41OTA3LTAuNzA0MzUgMC45NTg5OC0wLjk3ODUyLTAuMzQ0MzMtMC42MTY4OC0xLjAwMzEtMS4wMzUyLTEuNzU5OC0xLjAzNTJ6Ii8+CiAgPHBhdGggZD0ibTYuOTE1NCA0LjYyM2ExLjUyOTQgMS41Mjk0IDAgMCAxLTEuNTI5NCAxLjUyOTQgMS41Mjk0IDEuNTI5NCAwIDAgMS0xLjUyOTQtMS41Mjk0IDEuNTI5NCAxLjUyOTQgMCAwIDEgMS41Mjk0LTEuNTI5NCAxLjUyOTQgMS41Mjk0IDAgMCAxIDEuNTI5NCAxLjUyOTR6Ii8+CiAgPHBhdGggZD0ibTYuMTM1IDEzLjUzNWMwLTMuMjM5MiAyLjYyNTktNS44NjUgNS44NjUtNS44NjUgMy4yMzkyIDAgNS44NjUgMi42MjU5IDUuODY1IDUuODY1eiIvPgogIDxjaXJjbGUgY3g9IjEyIiBjeT0iMy43Njg1IiByPSIyLjk2ODUiLz4KIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-vega: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8ZyBjbGFzcz0ianAtaWNvbjEganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjMjEyMTIxIj4KICAgIDxwYXRoIGQ9Ik0xMC42IDUuNGwyLjItMy4ySDIuMnY3LjNsNC02LjZ6Ii8+CiAgICA8cGF0aCBkPSJNMTUuOCAyLjJsLTQuNCA2LjZMNyA2LjNsLTQuOCA4djUuNWgxNy42VjIuMmgtNHptLTcgMTUuNEg1LjV2LTQuNGgzLjN2NC40em00LjQgMEg5LjhWOS44aDMuNHY3Ljh6bTQuNCAwaC0zLjRWNi41aDMuNHYxMS4xeiIvPgogIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-word: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIwIDIwIj4KIDxnIGNsYXNzPSJqcC1pY29uMiIgZmlsbD0iIzQxNDE0MSI+CiAgPHJlY3QgeD0iMiIgeT0iMiIgd2lkdGg9IjE2IiBoZWlnaHQ9IjE2Ii8+CiA8L2c+CiA8ZyBjbGFzcz0ianAtaWNvbi1hY2NlbnQyIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSguNDMgLjA0MDEpIiBmaWxsPSIjZmZmIj4KICA8cGF0aCBkPSJtNC4xNCA4Ljc2cTAuMDY4Mi0xLjg5IDIuNDItMS44OSAxLjE2IDAgMS42OCAwLjQyIDAuNTY3IDAuNDEgMC41NjcgMS4xNnYzLjQ3cTAgMC40NjIgMC41MTQgMC40NjIgMC4xMDMgMCAwLjItMC4wMjMxdjAuNzE0cS0wLjM5OSAwLjEwMy0wLjY1MSAwLjEwMy0wLjQ1MiAwLTAuNjkzLTAuMjItMC4yMzEtMC4yLTAuMjg0LTAuNjYyLTAuOTU2IDAuODcyLTIgMC44NzItMC45MDMgMC0xLjQ3LTAuNDcyLTAuNTI1LTAuNDcyLTAuNTI1LTEuMjYgMC0wLjI2MiAwLjA0NTItMC40NzIgMC4wNTY3LTAuMjIgMC4xMTYtMC4zNzggMC4wNjgyLTAuMTY4IDAuMjMxLTAuMzA0IDAuMTU4LTAuMTQ3IDAuMjYyLTAuMjQyIDAuMTE2LTAuMDkxNCAwLjM2OC0wLjE2OCAwLjI2Mi0wLjA5MTQgMC4zOTktMC4xMjYgMC4xMzYtMC4wNDUyIDAuNDcyLTAuMTAzIDAuMzM2LTAuMDU3OCAwLjUwNC0wLjA3OTggMC4xNTgtMC4wMjMxIDAuNTY3LTAuMDc5OCAwLjU1Ni0wLjA2ODIgMC43NzctMC4yMjEgMC4yMi0wLjE1MiAwLjIyLTAuNDQxdi0wLjI1MnEwLTAuNDMtMC4zNTctMC42NjItMC4zMzYtMC4yMzEtMC45NzYtMC4yMzEtMC42NjIgMC0wLjk5OCAwLjI2Mi0wLjMzNiAwLjI1Mi0wLjM5OSAwLjc5OHptMS44OSAzLjY4cTAuNzg4IDAgMS4yNi0wLjQxIDAuNTA0LTAuNDIgMC41MDQtMC45MDN2LTEuMDVxLTAuMjg0IDAuMTM2LTAuODYxIDAuMjMxLTAuNTY3IDAuMDkxNC0wLjk4NyAwLjE1OC0wLjQyIDAuMDY4Mi0wLjc2NiAwLjMyNi0wLjMzNiAwLjI1Mi0wLjMzNiAwLjcwNHQwLjMwNCAwLjcwNCAwLjg2MSAwLjI1MnoiIHN0cm9rZS13aWR0aD0iMS4wNSIvPgogIDxwYXRoIGQ9Im0xMCA0LjU2aDAuOTQ1djMuMTVxMC42NTEtMC45NzYgMS44OS0wLjk3NiAxLjE2IDAgMS44OSAwLjg0IDAuNjgyIDAuODQgMC42ODIgMi4zMSAwIDEuNDctMC43MDQgMi40Mi0wLjcwNCAwLjg4Mi0xLjg5IDAuODgyLTEuMjYgMC0xLjg5LTEuMDJ2MC43NjZoLTAuODV6bTIuNjIgMy4wNHEtMC43NDYgMC0xLjE2IDAuNjQtMC40NTIgMC42My0wLjQ1MiAxLjY4IDAgMS4wNSAwLjQ1MiAxLjY4dDEuMTYgMC42M3EwLjc3NyAwIDEuMjYtMC42MyAwLjQ5NC0wLjY0IDAuNDk0LTEuNjggMC0xLjA1LTAuNDcyLTEuNjgtMC40NjItMC42NC0xLjI2LTAuNjR6IiBzdHJva2Utd2lkdGg9IjEuMDUiLz4KICA8cGF0aCBkPSJtMi43MyAxNS44IDEzLjYgMC4wMDgxYzAuMDA2OSAwIDAtMi42IDAtMi42IDAtMC4wMDc4LTEuMTUgMC0xLjE1IDAtMC4wMDY5IDAtMC4wMDgzIDEuNS0wLjAwODMgMS41LTJlLTMgLTAuMDAxNC0xMS4zLTAuMDAxNC0xMS4zLTAuMDAxNGwtMC4wMDU5Mi0xLjVjMC0wLjAwNzgtMS4xNyAwLjAwMTMtMS4xNyAwLjAwMTN6IiBzdHJva2Utd2lkdGg9Ii45NzUiLz4KIDwvZz4KPC9zdmc+Cg==);
  --jp-icon-yaml: url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIxNiIgdmlld0JveD0iMCAwIDIyIDIyIj4KICA8ZyBjbGFzcz0ianAtaWNvbi1jb250cmFzdDIganAtaWNvbi1zZWxlY3RhYmxlIiBmaWxsPSIjRDgxQjYwIj4KICAgIDxwYXRoIGQ9Ik03LjIgMTguNnYtNS40TDMgNS42aDMuM2wxLjQgMy4xYy4zLjkuNiAxLjYgMSAyLjUuMy0uOC42LTEuNiAxLTIuNWwxLjQtMy4xaDMuNGwtNC40IDcuNnY1LjVsLTIuOS0uMXoiLz4KICAgIDxjaXJjbGUgY2xhc3M9InN0MCIgY3g9IjE3LjYiIGN5PSIxNi41IiByPSIyLjEiLz4KICAgIDxjaXJjbGUgY2xhc3M9InN0MCIgY3g9IjE3LjYiIGN5PSIxMSIgcj0iMi4xIi8+CiAgPC9nPgo8L3N2Zz4K);
}

/* Icon CSS class declarations */

.jp-AddAboveIcon {
  background-image: var(--jp-icon-add-above);
}

.jp-AddBelowIcon {
  background-image: var(--jp-icon-add-below);
}

.jp-AddIcon {
  background-image: var(--jp-icon-add);
}

.jp-BellIcon {
  background-image: var(--jp-icon-bell);
}

.jp-BugDotIcon {
  background-image: var(--jp-icon-bug-dot);
}

.jp-BugIcon {
  background-image: var(--jp-icon-bug);
}

.jp-BuildIcon {
  background-image: var(--jp-icon-build);
}

.jp-CaretDownEmptyIcon {
  background-image: var(--jp-icon-caret-down-empty);
}

.jp-CaretDownEmptyThinIcon {
  background-image: var(--jp-icon-caret-down-empty-thin);
}

.jp-CaretDownIcon {
  background-image: var(--jp-icon-caret-down);
}

.jp-CaretLeftIcon {
  background-image: var(--jp-icon-caret-left);
}

.jp-CaretRightIcon {
  background-image: var(--jp-icon-caret-right);
}

.jp-CaretUpEmptyThinIcon {
  background-image: var(--jp-icon-caret-up-empty-thin);
}

.jp-CaretUpIcon {
  background-image: var(--jp-icon-caret-up);
}

.jp-CaseSensitiveIcon {
  background-image: var(--jp-icon-case-sensitive);
}

.jp-CheckIcon {
  background-image: var(--jp-icon-check);
}

.jp-CircleEmptyIcon {
  background-image: var(--jp-icon-circle-empty);
}

.jp-CircleIcon {
  background-image: var(--jp-icon-circle);
}

.jp-ClearIcon {
  background-image: var(--jp-icon-clear);
}

.jp-CloseIcon {
  background-image: var(--jp-icon-close);
}

.jp-CodeCheckIcon {
  background-image: var(--jp-icon-code-check);
}

.jp-CodeIcon {
  background-image: var(--jp-icon-code);
}

.jp-CollapseAllIcon {
  background-image: var(--jp-icon-collapse-all);
}

.jp-ConsoleIcon {
  background-image: var(--jp-icon-console);
}

.jp-CopyIcon {
  background-image: var(--jp-icon-copy);
}

.jp-CopyrightIcon {
  background-image: var(--jp-icon-copyright);
}

.jp-CutIcon {
  background-image: var(--jp-icon-cut);
}

.jp-DeleteIcon {
  background-image: var(--jp-icon-delete);
}

.jp-DownloadIcon {
  background-image: var(--jp-icon-download);
}

.jp-DuplicateIcon {
  background-image: var(--jp-icon-duplicate);
}

.jp-EditIcon {
  background-image: var(--jp-icon-edit);
}

.jp-EllipsesIcon {
  background-image: var(--jp-icon-ellipses);
}

.jp-ErrorIcon {
  background-image: var(--jp-icon-error);
}

.jp-ExpandAllIcon {
  background-image: var(--jp-icon-expand-all);
}

.jp-ExtensionIcon {
  background-image: var(--jp-icon-extension);
}

.jp-FastForwardIcon {
  background-image: var(--jp-icon-fast-forward);
}

.jp-FileIcon {
  background-image: var(--jp-icon-file);
}

.jp-FileUploadIcon {
  background-image: var(--jp-icon-file-upload);
}

.jp-FilterDotIcon {
  background-image: var(--jp-icon-filter-dot);
}

.jp-FilterIcon {
  background-image: var(--jp-icon-filter);
}

.jp-FilterListIcon {
  background-image: var(--jp-icon-filter-list);
}

.jp-FolderFavoriteIcon {
  background-image: var(--jp-icon-folder-favorite);
}

.jp-FolderIcon {
  background-image: var(--jp-icon-folder);
}

.jp-HomeIcon {
  background-image: var(--jp-icon-home);
}

.jp-Html5Icon {
  background-image: var(--jp-icon-html5);
}

.jp-ImageIcon {
  background-image: var(--jp-icon-image);
}

.jp-InfoIcon {
  background-image: var(--jp-icon-info);
}

.jp-InspectorIcon {
  background-image: var(--jp-icon-inspector);
}

.jp-JsonIcon {
  background-image: var(--jp-icon-json);
}

.jp-JuliaIcon {
  background-image: var(--jp-icon-julia);
}

.jp-JupyterFaviconIcon {
  background-image: var(--jp-icon-jupyter-favicon);
}

.jp-JupyterIcon {
  background-image: var(--jp-icon-jupyter);
}

.jp-JupyterlabWordmarkIcon {
  background-image: var(--jp-icon-jupyterlab-wordmark);
}

.jp-KernelIcon {
  background-image: var(--jp-icon-kernel);
}

.jp-KeyboardIcon {
  background-image: var(--jp-icon-keyboard);
}

.jp-LaunchIcon {
  background-image: var(--jp-icon-launch);
}

.jp-LauncherIcon {
  background-image: var(--jp-icon-launcher);
}

.jp-LineFormIcon {
  background-image: var(--jp-icon-line-form);
}

.jp-LinkIcon {
  background-image: var(--jp-icon-link);
}

.jp-ListIcon {
  background-image: var(--jp-icon-list);
}

.jp-MarkdownIcon {
  background-image: var(--jp-icon-markdown);
}

.jp-MoveDownIcon {
  background-image: var(--jp-icon-move-down);
}

.jp-MoveUpIcon {
  background-image: var(--jp-icon-move-up);
}

.jp-NewFolderIcon {
  background-image: var(--jp-icon-new-folder);
}

.jp-NotTrustedIcon {
  background-image: var(--jp-icon-not-trusted);
}

.jp-NotebookIcon {
  background-image: var(--jp-icon-notebook);
}

.jp-NumberingIcon {
  background-image: var(--jp-icon-numbering);
}

.jp-OfflineBoltIcon {
  background-image: var(--jp-icon-offline-bolt);
}

.jp-PaletteIcon {
  background-image: var(--jp-icon-palette);
}

.jp-PasteIcon {
  background-image: var(--jp-icon-paste);
}

.jp-PdfIcon {
  background-image: var(--jp-icon-pdf);
}

.jp-PythonIcon {
  background-image: var(--jp-icon-python);
}

.jp-RKernelIcon {
  background-image: var(--jp-icon-r-kernel);
}

.jp-ReactIcon {
  background-image: var(--jp-icon-react);
}

.jp-RedoIcon {
  background-image: var(--jp-icon-redo);
}

.jp-RefreshIcon {
  background-image: var(--jp-icon-refresh);
}

.jp-RegexIcon {
  background-image: var(--jp-icon-regex);
}

.jp-RunIcon {
  background-image: var(--jp-icon-run);
}

.jp-RunningIcon {
  background-image: var(--jp-icon-running);
}

.jp-SaveIcon {
  background-image: var(--jp-icon-save);
}

.jp-SearchIcon {
  background-image: var(--jp-icon-search);
}

.jp-SettingsIcon {
  background-image: var(--jp-icon-settings);
}

.jp-ShareIcon {
  background-image: var(--jp-icon-share);
}

.jp-SpreadsheetIcon {
  background-image: var(--jp-icon-spreadsheet);
}

.jp-StopIcon {
  background-image: var(--jp-icon-stop);
}

.jp-TabIcon {
  background-image: var(--jp-icon-tab);
}

.jp-TableRowsIcon {
  background-image: var(--jp-icon-table-rows);
}

.jp-TagIcon {
  background-image: var(--jp-icon-tag);
}

.jp-TerminalIcon {
  background-image: var(--jp-icon-terminal);
}

.jp-TextEditorIcon {
  background-image: var(--jp-icon-text-editor);
}

.jp-TocIcon {
  background-image: var(--jp-icon-toc);
}

.jp-TreeViewIcon {
  background-image: var(--jp-icon-tree-view);
}

.jp-TrustedIcon {
  background-image: var(--jp-icon-trusted);
}

.jp-UndoIcon {
  background-image: var(--jp-icon-undo);
}

.jp-UserIcon {
  background-image: var(--jp-icon-user);
}

.jp-UsersIcon {
  background-image: var(--jp-icon-users);
}

.jp-VegaIcon {
  background-image: var(--jp-icon-vega);
}

.jp-WordIcon {
  background-image: var(--jp-icon-word);
}

.jp-YamlIcon {
  background-image: var(--jp-icon-yaml);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/**
 * (DEPRECATED) Support for consuming icons as CSS background images
 */

.jp-Icon,
.jp-MaterialIcon {
  background-position: center;
  background-repeat: no-repeat;
  background-size: 16px;
  min-width: 16px;
  min-height: 16px;
}

.jp-Icon-cover {
  background-position: center;
  background-repeat: no-repeat;
  background-size: cover;
}

/**
 * (DEPRECATED) Support for specific CSS icon sizes
 */

.jp-Icon-16 {
  background-size: 16px;
  min-width: 16px;
  min-height: 16px;
}

.jp-Icon-18 {
  background-size: 18px;
  min-width: 18px;
  min-height: 18px;
}

.jp-Icon-20 {
  background-size: 20px;
  min-width: 20px;
  min-height: 20px;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.lm-TabBar .lm-TabBar-addButton {
  align-items: center;
  display: flex;
  padding: 4px;
  padding-bottom: 5px;
  margin-right: 1px;
  background-color: var(--jp-layout-color2);
}

.lm-TabBar .lm-TabBar-addButton:hover {
  background-color: var(--jp-layout-color1);
}

.lm-DockPanel-tabBar .lm-TabBar-tab {
  width: var(--jp-private-horizontal-tab-width);
}

.lm-DockPanel-tabBar .lm-TabBar-content {
  flex: unset;
}

.lm-DockPanel-tabBar[data-orientation='horizontal'] {
  flex: 1 1 auto;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/**
 * Support for icons as inline SVG HTMLElements
 */

/* recolor the primary elements of an icon */
.jp-icon0[fill] {
  fill: var(--jp-inverse-layout-color0);
}

.jp-icon1[fill] {
  fill: var(--jp-inverse-layout-color1);
}

.jp-icon2[fill] {
  fill: var(--jp-inverse-layout-color2);
}

.jp-icon3[fill] {
  fill: var(--jp-inverse-layout-color3);
}

.jp-icon4[fill] {
  fill: var(--jp-inverse-layout-color4);
}

.jp-icon0[stroke] {
  stroke: var(--jp-inverse-layout-color0);
}

.jp-icon1[stroke] {
  stroke: var(--jp-inverse-layout-color1);
}

.jp-icon2[stroke] {
  stroke: var(--jp-inverse-layout-color2);
}

.jp-icon3[stroke] {
  stroke: var(--jp-inverse-layout-color3);
}

.jp-icon4[stroke] {
  stroke: var(--jp-inverse-layout-color4);
}

/* recolor the accent elements of an icon */
.jp-icon-accent0[fill] {
  fill: var(--jp-layout-color0);
}

.jp-icon-accent1[fill] {
  fill: var(--jp-layout-color1);
}

.jp-icon-accent2[fill] {
  fill: var(--jp-layout-color2);
}

.jp-icon-accent3[fill] {
  fill: var(--jp-layout-color3);
}

.jp-icon-accent4[fill] {
  fill: var(--jp-layout-color4);
}

.jp-icon-accent0[stroke] {
  stroke: var(--jp-layout-color0);
}

.jp-icon-accent1[stroke] {
  stroke: var(--jp-layout-color1);
}

.jp-icon-accent2[stroke] {
  stroke: var(--jp-layout-color2);
}

.jp-icon-accent3[stroke] {
  stroke: var(--jp-layout-color3);
}

.jp-icon-accent4[stroke] {
  stroke: var(--jp-layout-color4);
}

/* set the color of an icon to transparent */
.jp-icon-none[fill] {
  fill: none;
}

.jp-icon-none[stroke] {
  stroke: none;
}

/* brand icon colors. Same for light and dark */
.jp-icon-brand0[fill] {
  fill: var(--jp-brand-color0);
}

.jp-icon-brand1[fill] {
  fill: var(--jp-brand-color1);
}

.jp-icon-brand2[fill] {
  fill: var(--jp-brand-color2);
}

.jp-icon-brand3[fill] {
  fill: var(--jp-brand-color3);
}

.jp-icon-brand4[fill] {
  fill: var(--jp-brand-color4);
}

.jp-icon-brand0[stroke] {
  stroke: var(--jp-brand-color0);
}

.jp-icon-brand1[stroke] {
  stroke: var(--jp-brand-color1);
}

.jp-icon-brand2[stroke] {
  stroke: var(--jp-brand-color2);
}

.jp-icon-brand3[stroke] {
  stroke: var(--jp-brand-color3);
}

.jp-icon-brand4[stroke] {
  stroke: var(--jp-brand-color4);
}

/* warn icon colors. Same for light and dark */
.jp-icon-warn0[fill] {
  fill: var(--jp-warn-color0);
}

.jp-icon-warn1[fill] {
  fill: var(--jp-warn-color1);
}

.jp-icon-warn2[fill] {
  fill: var(--jp-warn-color2);
}

.jp-icon-warn3[fill] {
  fill: var(--jp-warn-color3);
}

.jp-icon-warn0[stroke] {
  stroke: var(--jp-warn-color0);
}

.jp-icon-warn1[stroke] {
  stroke: var(--jp-warn-color1);
}

.jp-icon-warn2[stroke] {
  stroke: var(--jp-warn-color2);
}

.jp-icon-warn3[stroke] {
  stroke: var(--jp-warn-color3);
}

/* icon colors that contrast well with each other and most backgrounds */
.jp-icon-contrast0[fill] {
  fill: var(--jp-icon-contrast-color0);
}

.jp-icon-contrast1[fill] {
  fill: var(--jp-icon-contrast-color1);
}

.jp-icon-contrast2[fill] {
  fill: var(--jp-icon-contrast-color2);
}

.jp-icon-contrast3[fill] {
  fill: var(--jp-icon-contrast-color3);
}

.jp-icon-contrast0[stroke] {
  stroke: var(--jp-icon-contrast-color0);
}

.jp-icon-contrast1[stroke] {
  stroke: var(--jp-icon-contrast-color1);
}

.jp-icon-contrast2[stroke] {
  stroke: var(--jp-icon-contrast-color2);
}

.jp-icon-contrast3[stroke] {
  stroke: var(--jp-icon-contrast-color3);
}

.jp-icon-dot[fill] {
  fill: var(--jp-warn-color0);
}

.jp-jupyter-icon-color[fill] {
  fill: var(--jp-jupyter-icon-color, var(--jp-warn-color0));
}

.jp-notebook-icon-color[fill] {
  fill: var(--jp-notebook-icon-color, var(--jp-warn-color0));
}

.jp-json-icon-color[fill] {
  fill: var(--jp-json-icon-color, var(--jp-warn-color1));
}

.jp-console-icon-color[fill] {
  fill: var(--jp-console-icon-color, white);
}

.jp-console-icon-background-color[fill] {
  fill: var(--jp-console-icon-background-color, var(--jp-brand-color1));
}

.jp-terminal-icon-color[fill] {
  fill: var(--jp-terminal-icon-color, var(--jp-layout-color2));
}

.jp-terminal-icon-background-color[fill] {
  fill: var(
    --jp-terminal-icon-background-color,
    var(--jp-inverse-layout-color2)
  );
}

.jp-text-editor-icon-color[fill] {
  fill: var(--jp-text-editor-icon-color, var(--jp-inverse-layout-color3));
}

.jp-inspector-icon-color[fill] {
  fill: var(--jp-inspector-icon-color, var(--jp-inverse-layout-color3));
}

/* CSS for icons in selected filebrowser listing items */
.jp-DirListing-item.jp-mod-selected .jp-icon-selectable[fill] {
  fill: #fff;
}

.jp-DirListing-item.jp-mod-selected .jp-icon-selectable-inverse[fill] {
  fill: var(--jp-brand-color1);
}

/* stylelint-disable selector-max-class, selector-max-compound-selectors */

/**
* TODO: come up with non css-hack solution for showing the busy icon on top
*  of the close icon
* CSS for complex behavior of close icon of tabs in the main area tabbar
*/
.lm-DockPanel-tabBar
  .lm-TabBar-tab.lm-mod-closable.jp-mod-dirty
  > .lm-TabBar-tabCloseIcon
  > :not(:hover)
  > .jp-icon3[fill] {
  fill: none;
}

.lm-DockPanel-tabBar
  .lm-TabBar-tab.lm-mod-closable.jp-mod-dirty
  > .lm-TabBar-tabCloseIcon
  > :not(:hover)
  > .jp-icon-busy[fill] {
  fill: var(--jp-inverse-layout-color3);
}

/* stylelint-enable selector-max-class, selector-max-compound-selectors */

/* CSS for icons in status bar */
#jp-main-statusbar .jp-mod-selected .jp-icon-selectable[fill] {
  fill: #fff;
}

#jp-main-statusbar .jp-mod-selected .jp-icon-selectable-inverse[fill] {
  fill: var(--jp-brand-color1);
}

/* special handling for splash icon CSS. While the theme CSS reloads during
   splash, the splash icon can loose theming. To prevent that, we set a
   default for its color variable */
:root {
  --jp-warn-color0: var(--md-orange-700);
}

/* not sure what to do with this one, used in filebrowser listing */
.jp-DragIcon {
  margin-right: 4px;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/**
 * Support for alt colors for icons as inline SVG HTMLElements
 */

/* alt recolor the primary elements of an icon */
.jp-icon-alt .jp-icon0[fill] {
  fill: var(--jp-layout-color0);
}

.jp-icon-alt .jp-icon1[fill] {
  fill: var(--jp-layout-color1);
}

.jp-icon-alt .jp-icon2[fill] {
  fill: var(--jp-layout-color2);
}

.jp-icon-alt .jp-icon3[fill] {
  fill: var(--jp-layout-color3);
}

.jp-icon-alt .jp-icon4[fill] {
  fill: var(--jp-layout-color4);
}

.jp-icon-alt .jp-icon0[stroke] {
  stroke: var(--jp-layout-color0);
}

.jp-icon-alt .jp-icon1[stroke] {
  stroke: var(--jp-layout-color1);
}

.jp-icon-alt .jp-icon2[stroke] {
  stroke: var(--jp-layout-color2);
}

.jp-icon-alt .jp-icon3[stroke] {
  stroke: var(--jp-layout-color3);
}

.jp-icon-alt .jp-icon4[stroke] {
  stroke: var(--jp-layout-color4);
}

/* alt recolor the accent elements of an icon */
.jp-icon-alt .jp-icon-accent0[fill] {
  fill: var(--jp-inverse-layout-color0);
}

.jp-icon-alt .jp-icon-accent1[fill] {
  fill: var(--jp-inverse-layout-color1);
}

.jp-icon-alt .jp-icon-accent2[fill] {
  fill: var(--jp-inverse-layout-color2);
}

.jp-icon-alt .jp-icon-accent3[fill] {
  fill: var(--jp-inverse-layout-color3);
}

.jp-icon-alt .jp-icon-accent4[fill] {
  fill: var(--jp-inverse-layout-color4);
}

.jp-icon-alt .jp-icon-accent0[stroke] {
  stroke: var(--jp-inverse-layout-color0);
}

.jp-icon-alt .jp-icon-accent1[stroke] {
  stroke: var(--jp-inverse-layout-color1);
}

.jp-icon-alt .jp-icon-accent2[stroke] {
  stroke: var(--jp-inverse-layout-color2);
}

.jp-icon-alt .jp-icon-accent3[stroke] {
  stroke: var(--jp-inverse-layout-color3);
}

.jp-icon-alt .jp-icon-accent4[stroke] {
  stroke: var(--jp-inverse-layout-color4);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-icon-hoverShow:not(:hover) .jp-icon-hoverShow-content {
  display: none !important;
}

/**
 * Support for hover colors for icons as inline SVG HTMLElements
 */

/**
 * regular colors
 */

/* recolor the primary elements of an icon */
.jp-icon-hover :hover .jp-icon0-hover[fill] {
  fill: var(--jp-inverse-layout-color0);
}

.jp-icon-hover :hover .jp-icon1-hover[fill] {
  fill: var(--jp-inverse-layout-color1);
}

.jp-icon-hover :hover .jp-icon2-hover[fill] {
  fill: var(--jp-inverse-layout-color2);
}

.jp-icon-hover :hover .jp-icon3-hover[fill] {
  fill: var(--jp-inverse-layout-color3);
}

.jp-icon-hover :hover .jp-icon4-hover[fill] {
  fill: var(--jp-inverse-layout-color4);
}

.jp-icon-hover :hover .jp-icon0-hover[stroke] {
  stroke: var(--jp-inverse-layout-color0);
}

.jp-icon-hover :hover .jp-icon1-hover[stroke] {
  stroke: var(--jp-inverse-layout-color1);
}

.jp-icon-hover :hover .jp-icon2-hover[stroke] {
  stroke: var(--jp-inverse-layout-color2);
}

.jp-icon-hover :hover .jp-icon3-hover[stroke] {
  stroke: var(--jp-inverse-layout-color3);
}

.jp-icon-hover :hover .jp-icon4-hover[stroke] {
  stroke: var(--jp-inverse-layout-color4);
}

/* recolor the accent elements of an icon */
.jp-icon-hover :hover .jp-icon-accent0-hover[fill] {
  fill: var(--jp-layout-color0);
}

.jp-icon-hover :hover .jp-icon-accent1-hover[fill] {
  fill: var(--jp-layout-color1);
}

.jp-icon-hover :hover .jp-icon-accent2-hover[fill] {
  fill: var(--jp-layout-color2);
}

.jp-icon-hover :hover .jp-icon-accent3-hover[fill] {
  fill: var(--jp-layout-color3);
}

.jp-icon-hover :hover .jp-icon-accent4-hover[fill] {
  fill: var(--jp-layout-color4);
}

.jp-icon-hover :hover .jp-icon-accent0-hover[stroke] {
  stroke: var(--jp-layout-color0);
}

.jp-icon-hover :hover .jp-icon-accent1-hover[stroke] {
  stroke: var(--jp-layout-color1);
}

.jp-icon-hover :hover .jp-icon-accent2-hover[stroke] {
  stroke: var(--jp-layout-color2);
}

.jp-icon-hover :hover .jp-icon-accent3-hover[stroke] {
  stroke: var(--jp-layout-color3);
}

.jp-icon-hover :hover .jp-icon-accent4-hover[stroke] {
  stroke: var(--jp-layout-color4);
}

/* set the color of an icon to transparent */
.jp-icon-hover :hover .jp-icon-none-hover[fill] {
  fill: none;
}

.jp-icon-hover :hover .jp-icon-none-hover[stroke] {
  stroke: none;
}

/**
 * inverse colors
 */

/* inverse recolor the primary elements of an icon */
.jp-icon-hover.jp-icon-alt :hover .jp-icon0-hover[fill] {
  fill: var(--jp-layout-color0);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon1-hover[fill] {
  fill: var(--jp-layout-color1);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon2-hover[fill] {
  fill: var(--jp-layout-color2);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon3-hover[fill] {
  fill: var(--jp-layout-color3);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon4-hover[fill] {
  fill: var(--jp-layout-color4);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon0-hover[stroke] {
  stroke: var(--jp-layout-color0);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon1-hover[stroke] {
  stroke: var(--jp-layout-color1);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon2-hover[stroke] {
  stroke: var(--jp-layout-color2);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon3-hover[stroke] {
  stroke: var(--jp-layout-color3);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon4-hover[stroke] {
  stroke: var(--jp-layout-color4);
}

/* inverse recolor the accent elements of an icon */
.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent0-hover[fill] {
  fill: var(--jp-inverse-layout-color0);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent1-hover[fill] {
  fill: var(--jp-inverse-layout-color1);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent2-hover[fill] {
  fill: var(--jp-inverse-layout-color2);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent3-hover[fill] {
  fill: var(--jp-inverse-layout-color3);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent4-hover[fill] {
  fill: var(--jp-inverse-layout-color4);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent0-hover[stroke] {
  stroke: var(--jp-inverse-layout-color0);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent1-hover[stroke] {
  stroke: var(--jp-inverse-layout-color1);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent2-hover[stroke] {
  stroke: var(--jp-inverse-layout-color2);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent3-hover[stroke] {
  stroke: var(--jp-inverse-layout-color3);
}

.jp-icon-hover.jp-icon-alt :hover .jp-icon-accent4-hover[stroke] {
  stroke: var(--jp-inverse-layout-color4);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-IFrame {
  width: 100%;
  height: 100%;
}

.jp-IFrame > iframe {
  border: none;
}

/*
When drag events occur, `lm-mod-override-cursor` is added to the body.
Because iframes steal all cursor events, the following two rules are necessary
to suppress pointer events while resize drags are occurring. There may be a
better solution to this problem.
*/
body.lm-mod-override-cursor .jp-IFrame {
  position: relative;
}

body.lm-mod-override-cursor .jp-IFrame::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: transparent;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2016, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-HoverBox {
  position: fixed;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-FormGroup-content fieldset {
  border: none;
  padding: 0;
  min-width: 0;
  width: 100%;
}

/* stylelint-disable selector-max-type */

.jp-FormGroup-content fieldset .jp-inputFieldWrapper input,
.jp-FormGroup-content fieldset .jp-inputFieldWrapper select,
.jp-FormGroup-content fieldset .jp-inputFieldWrapper textarea {
  font-size: var(--jp-content-font-size2);
  border-color: var(--jp-input-border-color);
  border-style: solid;
  border-radius: var(--jp-border-radius);
  border-width: 1px;
  padding: 6px 8px;
  background: none;
  color: var(--jp-ui-font-color0);
  height: inherit;
}

.jp-FormGroup-content fieldset input[type='checkbox'] {
  position: relative;
  top: 2px;
  margin-left: 0;
}

.jp-FormGroup-content button.jp-mod-styled {
  cursor: pointer;
}

.jp-FormGroup-content .checkbox label {
  cursor: pointer;
  font-size: var(--jp-content-font-size1);
}

.jp-FormGroup-content .jp-root > fieldset > legend {
  display: none;
}

.jp-FormGroup-content .jp-root > fieldset > p {
  display: none;
}

/** copy of `input.jp-mod-styled:focus` style */
.jp-FormGroup-content fieldset input:focus,
.jp-FormGroup-content fieldset select:focus {
  -moz-outline-radius: unset;
  outline: var(--jp-border-width) solid var(--md-blue-500);
  outline-offset: -1px;
  box-shadow: inset 0 0 4px var(--md-blue-300);
}

.jp-FormGroup-content fieldset input:hover:not(:focus),
.jp-FormGroup-content fieldset select:hover:not(:focus) {
  background-color: var(--jp-border-color2);
}

/* stylelint-enable selector-max-type */

.jp-FormGroup-content .checkbox .field-description {
  /* Disable default description field for checkbox:
   because other widgets do not have description fields,
   we add descriptions to each widget on the field level.
  */
  display: none;
}

.jp-FormGroup-content #root__description {
  display: none;
}

.jp-FormGroup-content .jp-modifiedIndicator {
  width: 5px;
  background-color: var(--jp-brand-color2);
  margin-top: 0;
  margin-left: calc(var(--jp-private-settingeditor-modifier-indent) * -1);
  flex-shrink: 0;
}

.jp-FormGroup-content .jp-modifiedIndicator.jp-errorIndicator {
  background-color: var(--jp-error-color0);
  margin-right: 0.5em;
}

/* RJSF ARRAY style */

.jp-arrayFieldWrapper legend {
  font-size: var(--jp-content-font-size2);
  color: var(--jp-ui-font-color0);
  flex-basis: 100%;
  padding: 4px 0;
  font-weight: var(--jp-content-heading-font-weight);
  border-bottom: 1px solid var(--jp-border-color2);
}

.jp-arrayFieldWrapper .field-description {
  padding: 4px 0;
  white-space: pre-wrap;
}

.jp-arrayFieldWrapper .array-item {
  width: 100%;
  border: 1px solid var(--jp-border-color2);
  border-radius: 4px;
  margin: 4px;
}

.jp-ArrayOperations {
  display: flex;
  margin-left: 8px;
}

.jp-ArrayOperationsButton {
  margin: 2px;
}

.jp-ArrayOperationsButton .jp-icon3[fill] {
  fill: var(--jp-ui-font-color0);
}

button.jp-ArrayOperationsButton.jp-mod-styled:disabled {
  cursor: not-allowed;
  opacity: 0.5;
}

/* RJSF form validation error */

.jp-FormGroup-content .validationErrors {
  color: var(--jp-error-color0);
}

/* Hide panel level error as duplicated the field level error */
.jp-FormGroup-content .panel.errors {
  display: none;
}

/* RJSF normal content (settings-editor) */

.jp-FormGroup-contentNormal {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
}

.jp-FormGroup-contentNormal .jp-FormGroup-contentItem {
  margin-left: 7px;
  color: var(--jp-ui-font-color0);
}

.jp-FormGroup-contentNormal .jp-FormGroup-description {
  flex-basis: 100%;
  padding: 4px 7px;
}

.jp-FormGroup-contentNormal .jp-FormGroup-default {
  flex-basis: 100%;
  padding: 4px 7px;
}

.jp-FormGroup-contentNormal .jp-FormGroup-fieldLabel {
  font-size: var(--jp-content-font-size1);
  font-weight: normal;
  min-width: 120px;
}

.jp-FormGroup-contentNormal fieldset:not(:first-child) {
  margin-left: 7px;
}

.jp-FormGroup-contentNormal .field-array-of-string .array-item {
  /* Display `jp-ArrayOperations` buttons side-by-side with content except
    for small screens where flex-wrap will place them one below the other.
  */
  display: flex;
  align-items: center;
  flex-wrap: wrap;
}

.jp-FormGroup-contentNormal .jp-objectFieldWrapper .form-group {
  padding: 2px 8px 2px var(--jp-private-settingeditor-modifier-indent);
  margin-top: 2px;
}

/* RJSF compact content (metadata-form) */

.jp-FormGroup-content.jp-FormGroup-contentCompact {
  width: 100%;
}

.jp-FormGroup-contentCompact .form-group {
  display: flex;
  padding: 0.5em 0.2em 0.5em 0;
}

.jp-FormGroup-contentCompact
  .jp-FormGroup-compactTitle
  .jp-FormGroup-description {
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color2);
}

.jp-FormGroup-contentCompact .jp-FormGroup-fieldLabel {
  padding-bottom: 0.3em;
}

.jp-FormGroup-contentCompact .jp-inputFieldWrapper .form-control {
  width: 100%;
  box-sizing: border-box;
}

.jp-FormGroup-contentCompact .jp-arrayFieldWrapper .jp-FormGroup-compactTitle {
  padding-bottom: 7px;
}

.jp-FormGroup-contentCompact
  .jp-objectFieldWrapper
  .jp-objectFieldWrapper
  .form-group {
  padding: 2px 8px 2px var(--jp-private-settingeditor-modifier-indent);
  margin-top: 2px;
}

.jp-FormGroup-contentCompact ul.error-detail {
  margin-block-start: 0.5em;
  margin-block-end: 0.5em;
  padding-inline-start: 1em;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.jp-SidePanel {
  display: flex;
  flex-direction: column;
  min-width: var(--jp-sidebar-min-width);
  overflow-y: auto;
  color: var(--jp-ui-font-color1);
  background: var(--jp-layout-color1);
  font-size: var(--jp-ui-font-size1);
}

.jp-SidePanel-header {
  flex: 0 0 auto;
  display: flex;
  border-bottom: var(--jp-border-width) solid var(--jp-border-color2);
  font-size: var(--jp-ui-font-size0);
  font-weight: 600;
  letter-spacing: 1px;
  margin: 0;
  padding: 2px;
  text-transform: uppercase;
}

.jp-SidePanel-toolbar {
  flex: 0 0 auto;
}

.jp-SidePanel-content {
  flex: 1 1 auto;
}

.jp-SidePanel-toolbar,
.jp-AccordionPanel-toolbar {
  height: var(--jp-private-toolbar-height);
}

.jp-SidePanel-toolbar.jp-Toolbar-micro {
  display: none;
}

.lm-AccordionPanel .jp-AccordionPanel-title {
  box-sizing: border-box;
  line-height: 25px;
  margin: 0;
  display: flex;
  align-items: center;
  background: var(--jp-layout-color1);
  color: var(--jp-ui-font-color1);
  border-bottom: var(--jp-border-width) solid var(--jp-toolbar-border-color);
  box-shadow: var(--jp-toolbar-box-shadow);
  font-size: var(--jp-ui-font-size0);
}

.jp-AccordionPanel-title {
  cursor: pointer;
  user-select: none;
  -moz-user-select: none;
  -webkit-user-select: none;
  text-transform: uppercase;
}

.lm-AccordionPanel[data-orientation='horizontal'] > .jp-AccordionPanel-title {
  /* Title is rotated for horizontal accordion panel using CSS */
  display: block;
  transform-origin: top left;
  transform: rotate(-90deg) translate(-100%);
}

.jp-AccordionPanel-title .lm-AccordionPanel-titleLabel {
  user-select: none;
  text-overflow: ellipsis;
  white-space: nowrap;
  overflow: hidden;
}

.jp-AccordionPanel-title .lm-AccordionPanel-titleCollapser {
  transform: rotate(-90deg);
  margin: auto 0;
  height: 16px;
}

.jp-AccordionPanel-title.lm-mod-expanded .lm-AccordionPanel-titleCollapser {
  transform: rotate(0deg);
}

.lm-AccordionPanel .jp-AccordionPanel-toolbar {
  background: none;
  box-shadow: none;
  border: none;
  margin-left: auto;
}

.lm-AccordionPanel .lm-SplitPanel-handle:hover {
  background: var(--jp-layout-color3);
}

.jp-text-truncated {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2017, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-Spinner {
  position: absolute;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 10;
  left: 0;
  top: 0;
  width: 100%;
  height: 100%;
  background: var(--jp-layout-color0);
  outline: none;
}

.jp-SpinnerContent {
  font-size: 10px;
  margin: 50px auto;
  text-indent: -9999em;
  width: 3em;
  height: 3em;
  border-radius: 50%;
  background: var(--jp-brand-color3);
  background: linear-gradient(
    to right,
    #f37626 10%,
    rgba(255, 255, 255, 0) 42%
  );
  position: relative;
  animation: load3 1s infinite linear, fadeIn 1s;
}

.jp-SpinnerContent::before {
  width: 50%;
  height: 50%;
  background: #f37626;
  border-radius: 100% 0 0;
  position: absolute;
  top: 0;
  left: 0;
  content: '';
}

.jp-SpinnerContent::after {
  background: var(--jp-layout-color0);
  width: 75%;
  height: 75%;
  border-radius: 50%;
  content: '';
  margin: auto;
  position: absolute;
  top: 0;
  left: 0;
  bottom: 0;
  right: 0;
}

@keyframes fadeIn {
  0% {
    opacity: 0;
  }

  100% {
    opacity: 1;
  }
}

@keyframes load3 {
  0% {
    transform: rotate(0deg);
  }

  100% {
    transform: rotate(360deg);
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2017, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

button.jp-mod-styled {
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color0);
  border: none;
  box-sizing: border-box;
  text-align: center;
  line-height: 32px;
  height: 32px;
  padding: 0 12px;
  letter-spacing: 0.8px;
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
}

input.jp-mod-styled {
  background: var(--jp-input-background);
  height: 28px;
  box-sizing: border-box;
  border: var(--jp-border-width) solid var(--jp-border-color1);
  padding-left: 7px;
  padding-right: 7px;
  font-size: var(--jp-ui-font-size2);
  color: var(--jp-ui-font-color0);
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
}

input[type='checkbox'].jp-mod-styled {
  appearance: checkbox;
  -webkit-appearance: checkbox;
  -moz-appearance: checkbox;
  height: auto;
}

input.jp-mod-styled:focus {
  border: var(--jp-border-width) solid var(--md-blue-500);
  box-shadow: inset 0 0 4px var(--md-blue-300);
}

.jp-select-wrapper {
  display: flex;
  position: relative;
  flex-direction: column;
  padding: 1px;
  background-color: var(--jp-layout-color1);
  box-sizing: border-box;
  margin-bottom: 12px;
}

.jp-select-wrapper:not(.multiple) {
  height: 28px;
}

.jp-select-wrapper.jp-mod-focused select.jp-mod-styled {
  border: var(--jp-border-width) solid var(--jp-input-active-border-color);
  box-shadow: var(--jp-input-box-shadow);
  background-color: var(--jp-input-active-background);
}

select.jp-mod-styled:hover {
  cursor: pointer;
  color: var(--jp-ui-font-color0);
  background-color: var(--jp-input-hover-background);
  box-shadow: inset 0 0 1px rgba(0, 0, 0, 0.5);
}

select.jp-mod-styled {
  flex: 1 1 auto;
  width: 100%;
  font-size: var(--jp-ui-font-size2);
  background: var(--jp-input-background);
  color: var(--jp-ui-font-color0);
  padding: 0 25px 0 8px;
  border: var(--jp-border-width) solid var(--jp-input-border-color);
  border-radius: 0;
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
}

select.jp-mod-styled:not([multiple]) {
  height: 32px;
}

select.jp-mod-styled[multiple] {
  max-height: 200px;
  overflow-y: auto;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-switch {
  display: flex;
  align-items: center;
  padding-left: 4px;
  padding-right: 4px;
  font-size: var(--jp-ui-font-size1);
  background-color: transparent;
  color: var(--jp-ui-font-color1);
  border: none;
  height: 20px;
}

.jp-switch:hover {
  background-color: var(--jp-layout-color2);
}

.jp-switch-label {
  margin-right: 5px;
  font-family: var(--jp-ui-font-family);
}

.jp-switch-track {
  cursor: pointer;
  background-color: var(--jp-switch-color, var(--jp-border-color1));
  -webkit-transition: 0.4s;
  transition: 0.4s;
  border-radius: 34px;
  height: 16px;
  width: 35px;
  position: relative;
}

.jp-switch-track::before {
  content: '';
  position: absolute;
  height: 10px;
  width: 10px;
  margin: 3px;
  left: 0;
  background-color: var(--jp-ui-inverse-font-color1);
  -webkit-transition: 0.4s;
  transition: 0.4s;
  border-radius: 50%;
}

.jp-switch[aria-checked='true'] .jp-switch-track {
  background-color: var(--jp-switch-true-position-color, var(--jp-warn-color0));
}

.jp-switch[aria-checked='true'] .jp-switch-track::before {
  /* track width (35) - margins (3 + 3) - thumb width (10) */
  left: 19px;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2016, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

:root {
  --jp-private-toolbar-height: calc(
    28px + var(--jp-border-width)
  ); /* leave 28px for content */
}

.jp-Toolbar {
  color: var(--jp-ui-font-color1);
  flex: 0 0 auto;
  display: flex;
  flex-direction: row;
  border-bottom: var(--jp-border-width) solid var(--jp-toolbar-border-color);
  box-shadow: var(--jp-toolbar-box-shadow);
  background: var(--jp-toolbar-background);
  min-height: var(--jp-toolbar-micro-height);
  padding: 2px;
  z-index: 8;
  overflow-x: hidden;
}

/* Toolbar items */

.jp-Toolbar > .jp-Toolbar-item.jp-Toolbar-spacer {
  flex-grow: 1;
  flex-shrink: 1;
}

.jp-Toolbar-item.jp-Toolbar-kernelStatus {
  display: inline-block;
  width: 32px;
  background-repeat: no-repeat;
  background-position: center;
  background-size: 16px;
}

.jp-Toolbar > .jp-Toolbar-item {
  flex: 0 0 auto;
  display: flex;
  padding-left: 1px;
  padding-right: 1px;
  font-size: var(--jp-ui-font-size1);
  line-height: var(--jp-private-toolbar-height);
  height: 100%;
}

/* Toolbar buttons */

/* This is the div we use to wrap the react component into a Widget */
div.jp-ToolbarButton {
  color: transparent;
  border: none;
  box-sizing: border-box;
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
  padding: 0;
  margin: 0;
}

button.jp-ToolbarButtonComponent {
  background: var(--jp-layout-color1);
  border: none;
  box-sizing: border-box;
  outline: none;
  appearance: none;
  -webkit-appearance: none;
  -moz-appearance: none;
  padding: 0 6px;
  margin: 0;
  height: 24px;
  border-radius: var(--jp-border-radius);
  display: flex;
  align-items: center;
  text-align: center;
  font-size: 14px;
  min-width: unset;
  min-height: unset;
}

button.jp-ToolbarButtonComponent:disabled {
  opacity: 0.4;
}

button.jp-ToolbarButtonComponent > span {
  padding: 0;
  flex: 0 0 auto;
}

button.jp-ToolbarButtonComponent .jp-ToolbarButtonComponent-label {
  font-size: var(--jp-ui-font-size1);
  line-height: 100%;
  padding-left: 2px;
  color: var(--jp-ui-font-color1);
  font-family: var(--jp-ui-font-family);
}

#jp-main-dock-panel[data-mode='single-document']
  .jp-MainAreaWidget
  > .jp-Toolbar.jp-Toolbar-micro {
  padding: 0;
  min-height: 0;
}

#jp-main-dock-panel[data-mode='single-document']
  .jp-MainAreaWidget
  > .jp-Toolbar {
  border: none;
  box-shadow: none;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.jp-WindowedPanel-outer {
  position: relative;
  overflow-y: auto;
}

.jp-WindowedPanel-inner {
  position: relative;
}

.jp-WindowedPanel-window {
  position: absolute;
  left: 0;
  right: 0;
  overflow: visible;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/* Sibling imports */

body {
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
}

/* Disable native link decoration styles everywhere outside of dialog boxes */
a {
  text-decoration: unset;
  color: unset;
}

a:hover {
  text-decoration: unset;
  color: unset;
}

/* Accessibility for links inside dialog box text */
.jp-Dialog-content a {
  text-decoration: revert;
  color: var(--jp-content-link-color);
}

.jp-Dialog-content a:hover {
  text-decoration: revert;
}

/* Styles for ui-components */
.jp-Button {
  color: var(--jp-ui-font-color2);
  border-radius: var(--jp-border-radius);
  padding: 0 12px;
  font-size: var(--jp-ui-font-size1);

  /* Copy from blueprint 3 */
  display: inline-flex;
  flex-direction: row;
  border: none;
  cursor: pointer;
  align-items: center;
  justify-content: center;
  text-align: left;
  vertical-align: middle;
  min-height: 30px;
  min-width: 30px;
}

.jp-Button:disabled {
  cursor: not-allowed;
}

.jp-Button:empty {
  padding: 0 !important;
}

.jp-Button.jp-mod-small {
  min-height: 24px;
  min-width: 24px;
  font-size: 12px;
  padding: 0 7px;
}

/* Use our own theme for hover styles */
.jp-Button.jp-mod-minimal:hover {
  background-color: var(--jp-layout-color2);
}

.jp-Button.jp-mod-minimal {
  background: none;
}

.jp-InputGroup {
  display: block;
  position: relative;
}

.jp-InputGroup input {
  box-sizing: border-box;
  border: none;
  border-radius: 0;
  background-color: transparent;
  color: var(--jp-ui-font-color0);
  box-shadow: inset 0 0 0 var(--jp-border-width) var(--jp-input-border-color);
  padding-bottom: 0;
  padding-top: 0;
  padding-left: 10px;
  padding-right: 28px;
  position: relative;
  width: 100%;
  -webkit-appearance: none;
  -moz-appearance: none;
  appearance: none;
  font-size: 14px;
  font-weight: 400;
  height: 30px;
  line-height: 30px;
  outline: none;
  vertical-align: middle;
}

.jp-InputGroup input:focus {
  box-shadow: inset 0 0 0 var(--jp-border-width)
      var(--jp-input-active-box-shadow-color),
    inset 0 0 0 3px var(--jp-input-active-box-shadow-color);
}

.jp-InputGroup input:disabled {
  cursor: not-allowed;
  resize: block;
  background-color: var(--jp-layout-color2);
  color: var(--jp-ui-font-color2);
}

.jp-InputGroup input:disabled ~ span {
  cursor: not-allowed;
  color: var(--jp-ui-font-color2);
}

.jp-InputGroup input::placeholder,
input::placeholder {
  color: var(--jp-ui-font-color2);
}

.jp-InputGroupAction {
  position: absolute;
  bottom: 1px;
  right: 0;
  padding: 6px;
}

.jp-HTMLSelect.jp-DefaultStyle select {
  background-color: initial;
  border: none;
  border-radius: 0;
  box-shadow: none;
  color: var(--jp-ui-font-color0);
  display: block;
  font-size: var(--jp-ui-font-size1);
  font-family: var(--jp-ui-font-family);
  height: 24px;
  line-height: 14px;
  padding: 0 25px 0 10px;
  text-align: left;
  -moz-appearance: none;
  -webkit-appearance: none;
}

.jp-HTMLSelect.jp-DefaultStyle select:disabled {
  background-color: var(--jp-layout-color2);
  color: var(--jp-ui-font-color2);
  cursor: not-allowed;
  resize: block;
}

.jp-HTMLSelect.jp-DefaultStyle select:disabled ~ span {
  cursor: not-allowed;
}

/* Use our own theme for hover and option styles */
/* stylelint-disable-next-line selector-max-type */
.jp-HTMLSelect.jp-DefaultStyle select:hover,
.jp-HTMLSelect.jp-DefaultStyle select > option {
  background-color: var(--jp-layout-color2);
  color: var(--jp-ui-font-color0);
}

select {
  box-sizing: border-box;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Styles
|----------------------------------------------------------------------------*/

.jp-StatusBar-Widget {
  display: flex;
  align-items: center;
  background: var(--jp-layout-color2);
  min-height: var(--jp-statusbar-height);
  justify-content: space-between;
  padding: 0 10px;
}

.jp-StatusBar-Left {
  display: flex;
  align-items: center;
  flex-direction: row;
}

.jp-StatusBar-Middle {
  display: flex;
  align-items: center;
}

.jp-StatusBar-Right {
  display: flex;
  align-items: center;
  flex-direction: row-reverse;
}

.jp-StatusBar-Item {
  max-height: var(--jp-statusbar-height);
  margin: 0 2px;
  height: var(--jp-statusbar-height);
  white-space: nowrap;
  text-overflow: ellipsis;
  color: var(--jp-ui-font-color1);
  padding: 0 6px;
}

.jp-mod-highlighted:hover {
  background-color: var(--jp-layout-color3);
}

.jp-mod-clicked {
  background-color: var(--jp-brand-color1);
}

.jp-mod-clicked:hover {
  background-color: var(--jp-brand-color0);
}

.jp-mod-clicked .jp-StatusBar-TextItem {
  color: var(--jp-ui-inverse-font-color1);
}

.jp-StatusBar-HoverItem {
  box-shadow: '0px 4px 4px rgba(0, 0, 0, 0.25)';
}

.jp-StatusBar-TextItem {
  font-size: var(--jp-ui-font-size1);
  font-family: var(--jp-ui-font-family);
  line-height: 24px;
  color: var(--jp-ui-font-color1);
}

.jp-StatusBar-GroupItem {
  display: flex;
  align-items: center;
  flex-direction: row;
}

.jp-Statusbar-ProgressCircle svg {
  display: block;
  margin: 0 auto;
  width: 16px;
  height: 24px;
  align-self: normal;
}

.jp-Statusbar-ProgressCircle path {
  fill: var(--jp-inverse-layout-color3);
}

.jp-Statusbar-ProgressBar-progress-bar {
  height: 10px;
  width: 100px;
  border: solid 0.25px var(--jp-brand-color2);
  border-radius: 3px;
  overflow: hidden;
  align-self: center;
}

.jp-Statusbar-ProgressBar-progress-bar > div {
  background-color: var(--jp-brand-color2);
  background-image: linear-gradient(
    -45deg,
    rgba(255, 255, 255, 0.2) 25%,
    transparent 25%,
    transparent 50%,
    rgba(255, 255, 255, 0.2) 50%,
    rgba(255, 255, 255, 0.2) 75%,
    transparent 75%,
    transparent
  );
  background-size: 40px 40px;
  float: left;
  width: 0%;
  height: 100%;
  font-size: 12px;
  line-height: 14px;
  color: #fff;
  text-align: center;
  animation: jp-Statusbar-ExecutionTime-progress-bar 2s linear infinite;
}

.jp-Statusbar-ProgressBar-progress-bar p {
  color: var(--jp-ui-font-color1);
  font-family: var(--jp-ui-font-family);
  font-size: var(--jp-ui-font-size1);
  line-height: 10px;
  width: 100px;
}

@keyframes jp-Statusbar-ExecutionTime-progress-bar {
  0% {
    background-position: 0 0;
  }

  100% {
    background-position: 40px 40px;
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Variables
|----------------------------------------------------------------------------*/

:root {
  --jp-private-commandpalette-search-height: 28px;
}

/*-----------------------------------------------------------------------------
| Overall styles
|----------------------------------------------------------------------------*/

.lm-CommandPalette {
  padding-bottom: 0;
  color: var(--jp-ui-font-color1);
  background: var(--jp-layout-color1);

  /* This is needed so that all font sizing of children done in ems is
   * relative to this base size */
  font-size: var(--jp-ui-font-size1);
}

/*-----------------------------------------------------------------------------
| Modal variant
|----------------------------------------------------------------------------*/

.jp-ModalCommandPalette {
  position: absolute;
  z-index: 10000;
  top: 38px;
  left: 30%;
  margin: 0;
  padding: 4px;
  width: 40%;
  box-shadow: var(--jp-elevation-z4);
  border-radius: 4px;
  background: var(--jp-layout-color0);
}

.jp-ModalCommandPalette .lm-CommandPalette {
  max-height: 40vh;
}

.jp-ModalCommandPalette .lm-CommandPalette .lm-close-icon::after {
  display: none;
}

.jp-ModalCommandPalette .lm-CommandPalette .lm-CommandPalette-header {
  display: none;
}

.jp-ModalCommandPalette .lm-CommandPalette .lm-CommandPalette-item {
  margin-left: 4px;
  margin-right: 4px;
}

.jp-ModalCommandPalette
  .lm-CommandPalette
  .lm-CommandPalette-item.lm-mod-disabled {
  display: none;
}

/*-----------------------------------------------------------------------------
| Search
|----------------------------------------------------------------------------*/

.lm-CommandPalette-search {
  padding: 4px;
  background-color: var(--jp-layout-color1);
  z-index: 2;
}

.lm-CommandPalette-wrapper {
  overflow: overlay;
  padding: 0 9px;
  background-color: var(--jp-input-active-background);
  height: 30px;
  box-shadow: inset 0 0 0 var(--jp-border-width) var(--jp-input-border-color);
}

.lm-CommandPalette.lm-mod-focused .lm-CommandPalette-wrapper {
  box-shadow: inset 0 0 0 1px var(--jp-input-active-box-shadow-color),
    inset 0 0 0 3px var(--jp-input-active-box-shadow-color);
}

.jp-SearchIconGroup {
  color: white;
  background-color: var(--jp-brand-color1);
  position: absolute;
  top: 4px;
  right: 4px;
  padding: 5px 5px 1px;
}

.jp-SearchIconGroup svg {
  height: 20px;
  width: 20px;
}

.jp-SearchIconGroup .jp-icon3[fill] {
  fill: var(--jp-layout-color0);
}

.lm-CommandPalette-input {
  background: transparent;
  width: calc(100% - 18px);
  float: left;
  border: none;
  outline: none;
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color0);
  line-height: var(--jp-private-commandpalette-search-height);
}

.lm-CommandPalette-input::-webkit-input-placeholder,
.lm-CommandPalette-input::-moz-placeholder,
.lm-CommandPalette-input:-ms-input-placeholder {
  color: var(--jp-ui-font-color2);
  font-size: var(--jp-ui-font-size1);
}

/*-----------------------------------------------------------------------------
| Results
|----------------------------------------------------------------------------*/

.lm-CommandPalette-header:first-child {
  margin-top: 0;
}

.lm-CommandPalette-header {
  border-bottom: solid var(--jp-border-width) var(--jp-border-color2);
  color: var(--jp-ui-font-color1);
  cursor: pointer;
  display: flex;
  font-size: var(--jp-ui-font-size0);
  font-weight: 600;
  letter-spacing: 1px;
  margin-top: 8px;
  padding: 8px 0 8px 12px;
  text-transform: uppercase;
}

.lm-CommandPalette-header.lm-mod-active {
  background: var(--jp-layout-color2);
}

.lm-CommandPalette-header > mark {
  background-color: transparent;
  font-weight: bold;
  color: var(--jp-ui-font-color1);
}

.lm-CommandPalette-item {
  padding: 4px 12px 4px 4px;
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
  font-weight: 400;
  display: flex;
}

.lm-CommandPalette-item.lm-mod-disabled {
  color: var(--jp-ui-font-color2);
}

.lm-CommandPalette-item.lm-mod-active {
  color: var(--jp-ui-inverse-font-color1);
  background: var(--jp-brand-color1);
}

.lm-CommandPalette-item.lm-mod-active .lm-CommandPalette-itemLabel > mark {
  color: var(--jp-ui-inverse-font-color0);
}

.lm-CommandPalette-item.lm-mod-active .jp-icon-selectable[fill] {
  fill: var(--jp-layout-color0);
}

.lm-CommandPalette-item.lm-mod-active:hover:not(.lm-mod-disabled) {
  color: var(--jp-ui-inverse-font-color1);
  background: var(--jp-brand-color1);
}

.lm-CommandPalette-item:hover:not(.lm-mod-active):not(.lm-mod-disabled) {
  background: var(--jp-layout-color2);
}

.lm-CommandPalette-itemContent {
  overflow: hidden;
}

.lm-CommandPalette-itemLabel > mark {
  color: var(--jp-ui-font-color0);
  background-color: transparent;
  font-weight: bold;
}

.lm-CommandPalette-item.lm-mod-disabled mark {
  color: var(--jp-ui-font-color2);
}

.lm-CommandPalette-item .lm-CommandPalette-itemIcon {
  margin: 0 4px 0 0;
  position: relative;
  width: 16px;
  top: 2px;
  flex: 0 0 auto;
}

.lm-CommandPalette-item.lm-mod-disabled .lm-CommandPalette-itemIcon {
  opacity: 0.6;
}

.lm-CommandPalette-item .lm-CommandPalette-itemShortcut {
  flex: 0 0 auto;
}

.lm-CommandPalette-itemCaption {
  display: none;
}

.lm-CommandPalette-content {
  background-color: var(--jp-layout-color1);
}

.lm-CommandPalette-content:empty::after {
  content: 'No results';
  margin: auto;
  margin-top: 20px;
  width: 100px;
  display: block;
  font-size: var(--jp-ui-font-size2);
  font-family: var(--jp-ui-font-family);
  font-weight: lighter;
}

.lm-CommandPalette-emptyMessage {
  text-align: center;
  margin-top: 24px;
  line-height: 1.32;
  padding: 0 8px;
  color: var(--jp-content-font-color3);
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2017, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-Dialog {
  position: absolute;
  z-index: 10000;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  top: 0;
  left: 0;
  margin: 0;
  padding: 0;
  width: 100%;
  height: 100%;
  background: var(--jp-dialog-background);
}

.jp-Dialog-content {
  display: flex;
  flex-direction: column;
  margin-left: auto;
  margin-right: auto;
  background: var(--jp-layout-color1);
  padding: 24px 24px 12px;
  min-width: 300px;
  min-height: 150px;
  max-width: 1000px;
  max-height: 500px;
  box-sizing: border-box;
  box-shadow: var(--jp-elevation-z20);
  word-wrap: break-word;
  border-radius: var(--jp-border-radius);

  /* This is needed so that all font sizing of children done in ems is
   * relative to this base size */
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color1);
  resize: both;
}

.jp-Dialog-content.jp-Dialog-content-small {
  max-width: 500px;
}

.jp-Dialog-button {
  overflow: visible;
}

button.jp-Dialog-button:focus {
  outline: 1px solid var(--jp-brand-color1);
  outline-offset: 4px;
  -moz-outline-radius: 0;
}

button.jp-Dialog-button:focus::-moz-focus-inner {
  border: 0;
}

button.jp-Dialog-button.jp-mod-styled.jp-mod-accept:focus,
button.jp-Dialog-button.jp-mod-styled.jp-mod-warn:focus,
button.jp-Dialog-button.jp-mod-styled.jp-mod-reject:focus {
  outline-offset: 4px;
  -moz-outline-radius: 0;
}

button.jp-Dialog-button.jp-mod-styled.jp-mod-accept:focus {
  outline: 1px solid var(--jp-accept-color-normal, var(--jp-brand-color1));
}

button.jp-Dialog-button.jp-mod-styled.jp-mod-warn:focus {
  outline: 1px solid var(--jp-warn-color-normal, var(--jp-error-color1));
}

button.jp-Dialog-button.jp-mod-styled.jp-mod-reject:focus {
  outline: 1px solid var(--jp-reject-color-normal, var(--md-grey-600));
}

button.jp-Dialog-close-button {
  padding: 0;
  height: 100%;
  min-width: unset;
  min-height: unset;
}

.jp-Dialog-header {
  display: flex;
  justify-content: space-between;
  flex: 0 0 auto;
  padding-bottom: 12px;
  font-size: var(--jp-ui-font-size3);
  font-weight: 400;
  color: var(--jp-ui-font-color1);
}

.jp-Dialog-body {
  display: flex;
  flex-direction: column;
  flex: 1 1 auto;
  font-size: var(--jp-ui-font-size1);
  background: var(--jp-layout-color1);
  color: var(--jp-ui-font-color1);
  overflow: auto;
}

.jp-Dialog-footer {
  display: flex;
  flex-direction: row;
  justify-content: flex-end;
  align-items: center;
  flex: 0 0 auto;
  margin-left: -12px;
  margin-right: -12px;
  padding: 12px;
}

.jp-Dialog-checkbox {
  padding-right: 5px;
}

.jp-Dialog-checkbox > input:focus-visible {
  outline: 1px solid var(--jp-input-active-border-color);
  outline-offset: 1px;
}

.jp-Dialog-spacer {
  flex: 1 1 auto;
}

.jp-Dialog-title {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.jp-Dialog-body > .jp-select-wrapper {
  width: 100%;
}

.jp-Dialog-body > button {
  padding: 0 16px;
}

.jp-Dialog-body > label {
  line-height: 1.4;
  color: var(--jp-ui-font-color0);
}

.jp-Dialog-button.jp-mod-styled:not(:last-child) {
  margin-right: 12px;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.jp-Input-Boolean-Dialog {
  flex-direction: row-reverse;
  align-items: end;
  width: 100%;
}

.jp-Input-Boolean-Dialog > label {
  flex: 1 1 auto;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2016, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-MainAreaWidget > :focus {
  outline: none;
}

.jp-MainAreaWidget .jp-MainAreaWidget-error {
  padding: 6px;
}

.jp-MainAreaWidget .jp-MainAreaWidget-error > pre {
  width: auto;
  padding: 10px;
  background: var(--jp-error-color3);
  border: var(--jp-border-width) solid var(--jp-error-color1);
  border-radius: var(--jp-border-radius);
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
  white-space: pre-wrap;
  word-wrap: break-word;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/**
 * google-material-color v1.2.6
 * https://github.com/danlevan/google-material-color
 */
:root {
  --md-red-50: #ffebee;
  --md-red-100: #ffcdd2;
  --md-red-200: #ef9a9a;
  --md-red-300: #e57373;
  --md-red-400: #ef5350;
  --md-red-500: #f44336;
  --md-red-600: #e53935;
  --md-red-700: #d32f2f;
  --md-red-800: #c62828;
  --md-red-900: #b71c1c;
  --md-red-A100: #ff8a80;
  --md-red-A200: #ff5252;
  --md-red-A400: #ff1744;
  --md-red-A700: #d50000;
  --md-pink-50: #fce4ec;
  --md-pink-100: #f8bbd0;
  --md-pink-200: #f48fb1;
  --md-pink-300: #f06292;
  --md-pink-400: #ec407a;
  --md-pink-500: #e91e63;
  --md-pink-600: #d81b60;
  --md-pink-700: #c2185b;
  --md-pink-800: #ad1457;
  --md-pink-900: #880e4f;
  --md-pink-A100: #ff80ab;
  --md-pink-A200: #ff4081;
  --md-pink-A400: #f50057;
  --md-pink-A700: #c51162;
  --md-purple-50: #f3e5f5;
  --md-purple-100: #e1bee7;
  --md-purple-200: #ce93d8;
  --md-purple-300: #ba68c8;
  --md-purple-400: #ab47bc;
  --md-purple-500: #9c27b0;
  --md-purple-600: #8e24aa;
  --md-purple-700: #7b1fa2;
  --md-purple-800: #6a1b9a;
  --md-purple-900: #4a148c;
  --md-purple-A100: #ea80fc;
  --md-purple-A200: #e040fb;
  --md-purple-A400: #d500f9;
  --md-purple-A700: #a0f;
  --md-deep-purple-50: #ede7f6;
  --md-deep-purple-100: #d1c4e9;
  --md-deep-purple-200: #b39ddb;
  --md-deep-purple-300: #9575cd;
  --md-deep-purple-400: #7e57c2;
  --md-deep-purple-500: #673ab7;
  --md-deep-purple-600: #5e35b1;
  --md-deep-purple-700: #512da8;
  --md-deep-purple-800: #4527a0;
  --md-deep-purple-900: #311b92;
  --md-deep-purple-A100: #b388ff;
  --md-deep-purple-A200: #7c4dff;
  --md-deep-purple-A400: #651fff;
  --md-deep-purple-A700: #6200ea;
  --md-indigo-50: #e8eaf6;
  --md-indigo-100: #c5cae9;
  --md-indigo-200: #9fa8da;
  --md-indigo-300: #7986cb;
  --md-indigo-400: #5c6bc0;
  --md-indigo-500: #3f51b5;
  --md-indigo-600: #3949ab;
  --md-indigo-700: #303f9f;
  --md-indigo-800: #283593;
  --md-indigo-900: #1a237e;
  --md-indigo-A100: #8c9eff;
  --md-indigo-A200: #536dfe;
  --md-indigo-A400: #3d5afe;
  --md-indigo-A700: #304ffe;
  --md-blue-50: #e3f2fd;
  --md-blue-100: #bbdefb;
  --md-blue-200: #90caf9;
  --md-blue-300: #64b5f6;
  --md-blue-400: #42a5f5;
  --md-blue-500: #2196f3;
  --md-blue-600: #1e88e5;
  --md-blue-700: #1976d2;
  --md-blue-800: #1565c0;
  --md-blue-900: #0d47a1;
  --md-blue-A100: #82b1ff;
  --md-blue-A200: #448aff;
  --md-blue-A400: #2979ff;
  --md-blue-A700: #2962ff;
  --md-light-blue-50: #e1f5fe;
  --md-light-blue-100: #b3e5fc;
  --md-light-blue-200: #81d4fa;
  --md-light-blue-300: #4fc3f7;
  --md-light-blue-400: #29b6f6;
  --md-light-blue-500: #03a9f4;
  --md-light-blue-600: #039be5;
  --md-light-blue-700: #0288d1;
  --md-light-blue-800: #0277bd;
  --md-light-blue-900: #01579b;
  --md-light-blue-A100: #80d8ff;
  --md-light-blue-A200: #40c4ff;
  --md-light-blue-A400: #00b0ff;
  --md-light-blue-A700: #0091ea;
  --md-cyan-50: #e0f7fa;
  --md-cyan-100: #b2ebf2;
  --md-cyan-200: #80deea;
  --md-cyan-300: #4dd0e1;
  --md-cyan-400: #26c6da;
  --md-cyan-500: #00bcd4;
  --md-cyan-600: #00acc1;
  --md-cyan-700: #0097a7;
  --md-cyan-800: #00838f;
  --md-cyan-900: #006064;
  --md-cyan-A100: #84ffff;
  --md-cyan-A200: #18ffff;
  --md-cyan-A400: #00e5ff;
  --md-cyan-A700: #00b8d4;
  --md-teal-50: #e0f2f1;
  --md-teal-100: #b2dfdb;
  --md-teal-200: #80cbc4;
  --md-teal-300: #4db6ac;
  --md-teal-400: #26a69a;
  --md-teal-500: #009688;
  --md-teal-600: #00897b;
  --md-teal-700: #00796b;
  --md-teal-800: #00695c;
  --md-teal-900: #004d40;
  --md-teal-A100: #a7ffeb;
  --md-teal-A200: #64ffda;
  --md-teal-A400: #1de9b6;
  --md-teal-A700: #00bfa5;
  --md-green-50: #e8f5e9;
  --md-green-100: #c8e6c9;
  --md-green-200: #a5d6a7;
  --md-green-300: #81c784;
  --md-green-400: #66bb6a;
  --md-green-500: #4caf50;
  --md-green-600: #43a047;
  --md-green-700: #388e3c;
  --md-green-800: #2e7d32;
  --md-green-900: #1b5e20;
  --md-green-A100: #b9f6ca;
  --md-green-A200: #69f0ae;
  --md-green-A400: #00e676;
  --md-green-A700: #00c853;
  --md-light-green-50: #f1f8e9;
  --md-light-green-100: #dcedc8;
  --md-light-green-200: #c5e1a5;
  --md-light-green-300: #aed581;
  --md-light-green-400: #9ccc65;
  --md-light-green-500: #8bc34a;
  --md-light-green-600: #7cb342;
  --md-light-green-700: #689f38;
  --md-light-green-800: #558b2f;
  --md-light-green-900: #33691e;
  --md-light-green-A100: #ccff90;
  --md-light-green-A200: #b2ff59;
  --md-light-green-A400: #76ff03;
  --md-light-green-A700: #64dd17;
  --md-lime-50: #f9fbe7;
  --md-lime-100: #f0f4c3;
  --md-lime-200: #e6ee9c;
  --md-lime-300: #dce775;
  --md-lime-400: #d4e157;
  --md-lime-500: #cddc39;
  --md-lime-600: #c0ca33;
  --md-lime-700: #afb42b;
  --md-lime-800: #9e9d24;
  --md-lime-900: #827717;
  --md-lime-A100: #f4ff81;
  --md-lime-A200: #eeff41;
  --md-lime-A400: #c6ff00;
  --md-lime-A700: #aeea00;
  --md-yellow-50: #fffde7;
  --md-yellow-100: #fff9c4;
  --md-yellow-200: #fff59d;
  --md-yellow-300: #fff176;
  --md-yellow-400: #ffee58;
  --md-yellow-500: #ffeb3b;
  --md-yellow-600: #fdd835;
  --md-yellow-700: #fbc02d;
  --md-yellow-800: #f9a825;
  --md-yellow-900: #f57f17;
  --md-yellow-A100: #ffff8d;
  --md-yellow-A200: #ff0;
  --md-yellow-A400: #ffea00;
  --md-yellow-A700: #ffd600;
  --md-amber-50: #fff8e1;
  --md-amber-100: #ffecb3;
  --md-amber-200: #ffe082;
  --md-amber-300: #ffd54f;
  --md-amber-400: #ffca28;
  --md-amber-500: #ffc107;
  --md-amber-600: #ffb300;
  --md-amber-700: #ffa000;
  --md-amber-800: #ff8f00;
  --md-amber-900: #ff6f00;
  --md-amber-A100: #ffe57f;
  --md-amber-A200: #ffd740;
  --md-amber-A400: #ffc400;
  --md-amber-A700: #ffab00;
  --md-orange-50: #fff3e0;
  --md-orange-100: #ffe0b2;
  --md-orange-200: #ffcc80;
  --md-orange-300: #ffb74d;
  --md-orange-400: #ffa726;
  --md-orange-500: #ff9800;
  --md-orange-600: #fb8c00;
  --md-orange-700: #f57c00;
  --md-orange-800: #ef6c00;
  --md-orange-900: #e65100;
  --md-orange-A100: #ffd180;
  --md-orange-A200: #ffab40;
  --md-orange-A400: #ff9100;
  --md-orange-A700: #ff6d00;
  --md-deep-orange-50: #fbe9e7;
  --md-deep-orange-100: #ffccbc;
  --md-deep-orange-200: #ffab91;
  --md-deep-orange-300: #ff8a65;
  --md-deep-orange-400: #ff7043;
  --md-deep-orange-500: #ff5722;
  --md-deep-orange-600: #f4511e;
  --md-deep-orange-700: #e64a19;
  --md-deep-orange-800: #d84315;
  --md-deep-orange-900: #bf360c;
  --md-deep-orange-A100: #ff9e80;
  --md-deep-orange-A200: #ff6e40;
  --md-deep-orange-A400: #ff3d00;
  --md-deep-orange-A700: #dd2c00;
  --md-brown-50: #efebe9;
  --md-brown-100: #d7ccc8;
  --md-brown-200: #bcaaa4;
  --md-brown-300: #a1887f;
  --md-brown-400: #8d6e63;
  --md-brown-500: #795548;
  --md-brown-600: #6d4c41;
  --md-brown-700: #5d4037;
  --md-brown-800: #4e342e;
  --md-brown-900: #3e2723;
  --md-grey-50: #fafafa;
  --md-grey-100: #f5f5f5;
  --md-grey-200: #eee;
  --md-grey-300: #e0e0e0;
  --md-grey-400: #bdbdbd;
  --md-grey-500: #9e9e9e;
  --md-grey-600: #757575;
  --md-grey-700: #616161;
  --md-grey-800: #424242;
  --md-grey-900: #212121;
  --md-blue-grey-50: #eceff1;
  --md-blue-grey-100: #cfd8dc;
  --md-blue-grey-200: #b0bec5;
  --md-blue-grey-300: #90a4ae;
  --md-blue-grey-400: #78909c;
  --md-blue-grey-500: #607d8b;
  --md-blue-grey-600: #546e7a;
  --md-blue-grey-700: #455a64;
  --md-blue-grey-800: #37474f;
  --md-blue-grey-900: #263238;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2017, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| RenderedText
|----------------------------------------------------------------------------*/

:root {
  /* This is the padding value to fill the gaps between lines containing spans with background color. */
  --jp-private-code-span-padding: calc(
    (var(--jp-code-line-height) - 1) * var(--jp-code-font-size) / 2
  );
}

.jp-RenderedText {
  text-align: left;
  padding-left: var(--jp-code-padding);
  line-height: var(--jp-code-line-height);
  font-family: var(--jp-code-font-family);
}

.jp-RenderedText pre,
.jp-RenderedJavaScript pre,
.jp-RenderedHTMLCommon pre {
  color: var(--jp-content-font-color1);
  font-size: var(--jp-code-font-size);
  border: none;
  margin: 0;
  padding: 0;
}

.jp-RenderedText pre a:link {
  text-decoration: none;
  color: var(--jp-content-link-color);
}

.jp-RenderedText pre a:hover {
  text-decoration: underline;
  color: var(--jp-content-link-color);
}

.jp-RenderedText pre a:visited {
  text-decoration: none;
  color: var(--jp-content-link-color);
}

/* console foregrounds and backgrounds */
.jp-RenderedText pre .ansi-black-fg {
  color: #3e424d;
}

.jp-RenderedText pre .ansi-red-fg {
  color: #e75c58;
}

.jp-RenderedText pre .ansi-green-fg {
  color: #00a250;
}

.jp-RenderedText pre .ansi-yellow-fg {
  color: #ddb62b;
}

.jp-RenderedText pre .ansi-blue-fg {
  color: #208ffb;
}

.jp-RenderedText pre .ansi-magenta-fg {
  color: #d160c4;
}

.jp-RenderedText pre .ansi-cyan-fg {
  color: #60c6c8;
}

.jp-RenderedText pre .ansi-white-fg {
  color: #c5c1b4;
}

.jp-RenderedText pre .ansi-black-bg {
  background-color: #3e424d;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-red-bg {
  background-color: #e75c58;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-green-bg {
  background-color: #00a250;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-yellow-bg {
  background-color: #ddb62b;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-blue-bg {
  background-color: #208ffb;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-magenta-bg {
  background-color: #d160c4;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-cyan-bg {
  background-color: #60c6c8;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-white-bg {
  background-color: #c5c1b4;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-black-intense-fg {
  color: #282c36;
}

.jp-RenderedText pre .ansi-red-intense-fg {
  color: #b22b31;
}

.jp-RenderedText pre .ansi-green-intense-fg {
  color: #007427;
}

.jp-RenderedText pre .ansi-yellow-intense-fg {
  color: #b27d12;
}

.jp-RenderedText pre .ansi-blue-intense-fg {
  color: #0065ca;
}

.jp-RenderedText pre .ansi-magenta-intense-fg {
  color: #a03196;
}

.jp-RenderedText pre .ansi-cyan-intense-fg {
  color: #258f8f;
}

.jp-RenderedText pre .ansi-white-intense-fg {
  color: #a1a6b2;
}

.jp-RenderedText pre .ansi-black-intense-bg {
  background-color: #282c36;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-red-intense-bg {
  background-color: #b22b31;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-green-intense-bg {
  background-color: #007427;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-yellow-intense-bg {
  background-color: #b27d12;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-blue-intense-bg {
  background-color: #0065ca;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-magenta-intense-bg {
  background-color: #a03196;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-cyan-intense-bg {
  background-color: #258f8f;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-white-intense-bg {
  background-color: #a1a6b2;
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-default-inverse-fg {
  color: var(--jp-ui-inverse-font-color0);
}

.jp-RenderedText pre .ansi-default-inverse-bg {
  background-color: var(--jp-inverse-layout-color0);
  padding: var(--jp-private-code-span-padding) 0;
}

.jp-RenderedText pre .ansi-bold {
  font-weight: bold;
}

.jp-RenderedText pre .ansi-underline {
  text-decoration: underline;
}

.jp-RenderedText[data-mime-type='application/vnd.jupyter.stderr'] {
  background: var(--jp-rendermime-error-background);
  padding-top: var(--jp-code-padding);
}

/*-----------------------------------------------------------------------------
| RenderedLatex
|----------------------------------------------------------------------------*/

.jp-RenderedLatex {
  color: var(--jp-content-font-color1);
  font-size: var(--jp-content-font-size1);
  line-height: var(--jp-content-line-height);
}

/* Left-justify outputs.*/
.jp-OutputArea-output.jp-RenderedLatex {
  padding: var(--jp-code-padding);
  text-align: left;
}

/*-----------------------------------------------------------------------------
| RenderedHTML
|----------------------------------------------------------------------------*/

.jp-RenderedHTMLCommon {
  color: var(--jp-content-font-color1);
  font-family: var(--jp-content-font-family);
  font-size: var(--jp-content-font-size1);
  line-height: var(--jp-content-line-height);

  /* Give a bit more R padding on Markdown text to keep line lengths reasonable */
  padding-right: 20px;
}

.jp-RenderedHTMLCommon em {
  font-style: italic;
}

.jp-RenderedHTMLCommon strong {
  font-weight: bold;
}

.jp-RenderedHTMLCommon u {
  text-decoration: underline;
}

.jp-RenderedHTMLCommon a:link {
  text-decoration: none;
  color: var(--jp-content-link-color);
}

.jp-RenderedHTMLCommon a:hover {
  text-decoration: underline;
  color: var(--jp-content-link-color);
}

.jp-RenderedHTMLCommon a:visited {
  text-decoration: none;
  color: var(--jp-content-link-color);
}

/* Headings */

.jp-RenderedHTMLCommon h1,
.jp-RenderedHTMLCommon h2,
.jp-RenderedHTMLCommon h3,
.jp-RenderedHTMLCommon h4,
.jp-RenderedHTMLCommon h5,
.jp-RenderedHTMLCommon h6 {
  line-height: var(--jp-content-heading-line-height);
  font-weight: var(--jp-content-heading-font-weight);
  font-style: normal;
  margin: var(--jp-content-heading-margin-top) 0
    var(--jp-content-heading-margin-bottom) 0;
}

.jp-RenderedHTMLCommon h1:first-child,
.jp-RenderedHTMLCommon h2:first-child,
.jp-RenderedHTMLCommon h3:first-child,
.jp-RenderedHTMLCommon h4:first-child,
.jp-RenderedHTMLCommon h5:first-child,
.jp-RenderedHTMLCommon h6:first-child {
  margin-top: calc(0.5 * var(--jp-content-heading-margin-top));
}

.jp-RenderedHTMLCommon h1:last-child,
.jp-RenderedHTMLCommon h2:last-child,
.jp-RenderedHTMLCommon h3:last-child,
.jp-RenderedHTMLCommon h4:last-child,
.jp-RenderedHTMLCommon h5:last-child,
.jp-RenderedHTMLCommon h6:last-child {
  margin-bottom: calc(0.5 * var(--jp-content-heading-margin-bottom));
}

.jp-RenderedHTMLCommon h1 {
  font-size: var(--jp-content-font-size5);
}

.jp-RenderedHTMLCommon h2 {
  font-size: var(--jp-content-font-size4);
}

.jp-RenderedHTMLCommon h3 {
  font-size: var(--jp-content-font-size3);
}

.jp-RenderedHTMLCommon h4 {
  font-size: var(--jp-content-font-size2);
}

.jp-RenderedHTMLCommon h5 {
  font-size: var(--jp-content-font-size1);
}

.jp-RenderedHTMLCommon h6 {
  font-size: var(--jp-content-font-size0);
}

/* Lists */

/* stylelint-disable selector-max-type, selector-max-compound-selectors */

.jp-RenderedHTMLCommon ul:not(.list-inline),
.jp-RenderedHTMLCommon ol:not(.list-inline) {
  padding-left: 2em;
}

.jp-RenderedHTMLCommon ul {
  list-style: disc;
}

.jp-RenderedHTMLCommon ul ul {
  list-style: square;
}

.jp-RenderedHTMLCommon ul ul ul {
  list-style: circle;
}

.jp-RenderedHTMLCommon ol {
  list-style: decimal;
}

.jp-RenderedHTMLCommon ol ol {
  list-style: upper-alpha;
}

.jp-RenderedHTMLCommon ol ol ol {
  list-style: lower-alpha;
}

.jp-RenderedHTMLCommon ol ol ol ol {
  list-style: lower-roman;
}

.jp-RenderedHTMLCommon ol ol ol ol ol {
  list-style: decimal;
}

.jp-RenderedHTMLCommon ol,
.jp-RenderedHTMLCommon ul {
  margin-bottom: 1em;
}

.jp-RenderedHTMLCommon ul ul,
.jp-RenderedHTMLCommon ul ol,
.jp-RenderedHTMLCommon ol ul,
.jp-RenderedHTMLCommon ol ol {
  margin-bottom: 0;
}

/* stylelint-enable selector-max-type, selector-max-compound-selectors */

.jp-RenderedHTMLCommon hr {
  color: var(--jp-border-color2);
  background-color: var(--jp-border-color1);
  margin-top: 1em;
  margin-bottom: 1em;
}

.jp-RenderedHTMLCommon > pre {
  margin: 1.5em 2em;
}

.jp-RenderedHTMLCommon pre,
.jp-RenderedHTMLCommon code {
  border: 0;
  background-color: var(--jp-layout-color0);
  color: var(--jp-content-font-color1);
  font-family: var(--jp-code-font-family);
  font-size: inherit;
  line-height: var(--jp-code-line-height);
  padding: 0;
  white-space: pre-wrap;
}

.jp-RenderedHTMLCommon :not(pre) > code {
  background-color: var(--jp-layout-color2);
  padding: 1px 5px;
}

/* Tables */

.jp-RenderedHTMLCommon table {
  border-collapse: collapse;
  border-spacing: 0;
  border: none;
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
  table-layout: fixed;
  margin-left: auto;
  margin-bottom: 1em;
  margin-right: auto;
}

.jp-RenderedHTMLCommon thead {
  border-bottom: var(--jp-border-width) solid var(--jp-border-color1);
  vertical-align: bottom;
}

.jp-RenderedHTMLCommon td,
.jp-RenderedHTMLCommon th,
.jp-RenderedHTMLCommon tr {
  vertical-align: middle;
  padding: 0.5em;
  line-height: normal;
  white-space: normal;
  max-width: none;
  border: none;
}

.jp-RenderedMarkdown.jp-RenderedHTMLCommon td,
.jp-RenderedMarkdown.jp-RenderedHTMLCommon th {
  max-width: none;
}

:not(.jp-RenderedMarkdown).jp-RenderedHTMLCommon td,
:not(.jp-RenderedMarkdown).jp-RenderedHTMLCommon th,
:not(.jp-RenderedMarkdown).jp-RenderedHTMLCommon tr {
  text-align: right;
}

.jp-RenderedHTMLCommon th {
  font-weight: bold;
}

.jp-RenderedHTMLCommon tbody tr:nth-child(odd) {
  background: var(--jp-layout-color0);
}

.jp-RenderedHTMLCommon tbody tr:nth-child(even) {
  background: var(--jp-rendermime-table-row-background);
}

.jp-RenderedHTMLCommon tbody tr:hover {
  background: var(--jp-rendermime-table-row-hover-background);
}

.jp-RenderedHTMLCommon p {
  text-align: left;
  margin: 0;
  margin-bottom: 1em;
}

.jp-RenderedHTMLCommon img {
  -moz-force-broken-image-icon: 1;
}

/* Restrict to direct children as other images could be nested in other content. */
.jp-RenderedHTMLCommon > img {
  display: block;
  margin-left: 0;
  margin-right: 0;
  margin-bottom: 1em;
}

/* Change color behind transparent images if they need it... */
[data-jp-theme-light='false'] .jp-RenderedImage img.jp-needs-light-background {
  background-color: var(--jp-inverse-layout-color1);
}

[data-jp-theme-light='true'] .jp-RenderedImage img.jp-needs-dark-background {
  background-color: var(--jp-inverse-layout-color1);
}

.jp-RenderedHTMLCommon img,
.jp-RenderedImage img,
.jp-RenderedHTMLCommon svg,
.jp-RenderedSVG svg {
  max-width: 100%;
  height: auto;
}

.jp-RenderedHTMLCommon img.jp-mod-unconfined,
.jp-RenderedImage img.jp-mod-unconfined,
.jp-RenderedHTMLCommon svg.jp-mod-unconfined,
.jp-RenderedSVG svg.jp-mod-unconfined {
  max-width: none;
}

.jp-RenderedHTMLCommon .alert {
  padding: var(--jp-notebook-padding);
  border: var(--jp-border-width) solid transparent;
  border-radius: var(--jp-border-radius);
  margin-bottom: 1em;
}

.jp-RenderedHTMLCommon .alert-info {
  color: var(--jp-info-color0);
  background-color: var(--jp-info-color3);
  border-color: var(--jp-info-color2);
}

.jp-RenderedHTMLCommon .alert-info hr {
  border-color: var(--jp-info-color3);
}

.jp-RenderedHTMLCommon .alert-info > p:last-child,
.jp-RenderedHTMLCommon .alert-info > ul:last-child {
  margin-bottom: 0;
}

.jp-RenderedHTMLCommon .alert-warning {
  color: var(--jp-warn-color0);
  background-color: var(--jp-warn-color3);
  border-color: var(--jp-warn-color2);
}

.jp-RenderedHTMLCommon .alert-warning hr {
  border-color: var(--jp-warn-color3);
}

.jp-RenderedHTMLCommon .alert-warning > p:last-child,
.jp-RenderedHTMLCommon .alert-warning > ul:last-child {
  margin-bottom: 0;
}

.jp-RenderedHTMLCommon .alert-success {
  color: var(--jp-success-color0);
  background-color: var(--jp-success-color3);
  border-color: var(--jp-success-color2);
}

.jp-RenderedHTMLCommon .alert-success hr {
  border-color: var(--jp-success-color3);
}

.jp-RenderedHTMLCommon .alert-success > p:last-child,
.jp-RenderedHTMLCommon .alert-success > ul:last-child {
  margin-bottom: 0;
}

.jp-RenderedHTMLCommon .alert-danger {
  color: var(--jp-error-color0);
  background-color: var(--jp-error-color3);
  border-color: var(--jp-error-color2);
}

.jp-RenderedHTMLCommon .alert-danger hr {
  border-color: var(--jp-error-color3);
}

.jp-RenderedHTMLCommon .alert-danger > p:last-child,
.jp-RenderedHTMLCommon .alert-danger > ul:last-child {
  margin-bottom: 0;
}

.jp-RenderedHTMLCommon blockquote {
  margin: 1em 2em;
  padding: 0 1em;
  border-left: 5px solid var(--jp-border-color2);
}

a.jp-InternalAnchorLink {
  visibility: hidden;
  margin-left: 8px;
  color: var(--md-blue-800);
}

h1:hover .jp-InternalAnchorLink,
h2:hover .jp-InternalAnchorLink,
h3:hover .jp-InternalAnchorLink,
h4:hover .jp-InternalAnchorLink,
h5:hover .jp-InternalAnchorLink,
h6:hover .jp-InternalAnchorLink {
  visibility: visible;
}

.jp-RenderedHTMLCommon kbd {
  background-color: var(--jp-rendermime-table-row-background);
  border: 1px solid var(--jp-border-color0);
  border-bottom-color: var(--jp-border-color2);
  border-radius: 3px;
  box-shadow: inset 0 -1px 0 rgba(0, 0, 0, 0.25);
  display: inline-block;
  font-size: var(--jp-ui-font-size0);
  line-height: 1em;
  padding: 0.2em 0.5em;
}

/* Most direct children of .jp-RenderedHTMLCommon have a margin-bottom of 1.0.
 * At the bottom of cells this is a bit too much as there is also spacing
 * between cells. Going all the way to 0 gets too tight between markdown and
 * code cells.
 */
.jp-RenderedHTMLCommon > *:last-child {
  margin-bottom: 0.5em;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Copyright (c) 2014-2017, PhosphorJS Contributors
|
| Distributed under the terms of the BSD 3-Clause License.
|
| The full license is in the file LICENSE, distributed with this software.
|----------------------------------------------------------------------------*/

.lm-cursor-backdrop {
  position: fixed;
  width: 200px;
  height: 200px;
  margin-top: -100px;
  margin-left: -100px;
  will-change: transform;
  z-index: 100;
}

.lm-mod-drag-image {
  will-change: transform;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.jp-lineFormSearch {
  padding: 4px 12px;
  background-color: var(--jp-layout-color2);
  box-shadow: var(--jp-toolbar-box-shadow);
  z-index: 2;
  font-size: var(--jp-ui-font-size1);
}

.jp-lineFormCaption {
  font-size: var(--jp-ui-font-size0);
  line-height: var(--jp-ui-font-size1);
  margin-top: 4px;
  color: var(--jp-ui-font-color0);
}

.jp-baseLineForm {
  border: none;
  border-radius: 0;
  position: absolute;
  background-size: 16px;
  background-repeat: no-repeat;
  background-position: center;
  outline: none;
}

.jp-lineFormButtonContainer {
  top: 4px;
  right: 8px;
  height: 24px;
  padding: 0 12px;
  width: 12px;
}

.jp-lineFormButtonIcon {
  top: 0;
  right: 0;
  background-color: var(--jp-brand-color1);
  height: 100%;
  width: 100%;
  box-sizing: border-box;
  padding: 4px 6px;
}

.jp-lineFormButton {
  top: 0;
  right: 0;
  background-color: transparent;
  height: 100%;
  width: 100%;
  box-sizing: border-box;
}

.jp-lineFormWrapper {
  overflow: hidden;
  padding: 0 8px;
  border: 1px solid var(--jp-border-color0);
  background-color: var(--jp-input-active-background);
  height: 22px;
}

.jp-lineFormWrapperFocusWithin {
  border: var(--jp-border-width) solid var(--md-blue-500);
  box-shadow: inset 0 0 4px var(--md-blue-300);
}

.jp-lineFormInput {
  background: transparent;
  width: 200px;
  height: 100%;
  border: none;
  outline: none;
  color: var(--jp-ui-font-color0);
  line-height: 28px;
}

/*-----------------------------------------------------------------------------
| Copyright (c) 2014-2016, Jupyter Development Team.
|
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-JSONEditor {
  display: flex;
  flex-direction: column;
  width: 100%;
}

.jp-JSONEditor-host {
  flex: 1 1 auto;
  border: var(--jp-border-width) solid var(--jp-input-border-color);
  border-radius: 0;
  background: var(--jp-layout-color0);
  min-height: 50px;
  padding: 1px;
}

.jp-JSONEditor.jp-mod-error .jp-JSONEditor-host {
  border-color: red;
  outline-color: red;
}

.jp-JSONEditor-header {
  display: flex;
  flex: 1 0 auto;
  padding: 0 0 0 12px;
}

.jp-JSONEditor-header label {
  flex: 0 0 auto;
}

.jp-JSONEditor-commitButton {
  height: 16px;
  width: 16px;
  background-size: 18px;
  background-repeat: no-repeat;
  background-position: center;
}

.jp-JSONEditor-host.jp-mod-focused {
  background-color: var(--jp-input-active-background);
  border: 1px solid var(--jp-input-active-border-color);
  box-shadow: var(--jp-input-box-shadow);
}

.jp-Editor.jp-mod-dropTarget {
  border: var(--jp-border-width) solid var(--jp-input-active-border-color);
  box-shadow: var(--jp-input-box-shadow);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/
.jp-DocumentSearch-input {
  border: none;
  outline: none;
  color: var(--jp-ui-font-color0);
  font-size: var(--jp-ui-font-size1);
  background-color: var(--jp-layout-color0);
  font-family: var(--jp-ui-font-family);
  padding: 2px 1px;
  resize: none;
}

.jp-DocumentSearch-overlay {
  position: absolute;
  background-color: var(--jp-toolbar-background);
  border-bottom: var(--jp-border-width) solid var(--jp-toolbar-border-color);
  border-left: var(--jp-border-width) solid var(--jp-toolbar-border-color);
  top: 0;
  right: 0;
  z-index: 7;
  min-width: 405px;
  padding: 2px;
  font-size: var(--jp-ui-font-size1);

  --jp-private-document-search-button-height: 20px;
}

.jp-DocumentSearch-overlay button {
  background-color: var(--jp-toolbar-background);
  outline: 0;
}

.jp-DocumentSearch-overlay button:hover {
  background-color: var(--jp-layout-color2);
}

.jp-DocumentSearch-overlay button:active {
  background-color: var(--jp-layout-color3);
}

.jp-DocumentSearch-overlay-row {
  display: flex;
  align-items: center;
  margin-bottom: 2px;
}

.jp-DocumentSearch-button-content {
  display: inline-block;
  cursor: pointer;
  box-sizing: border-box;
  width: 100%;
  height: 100%;
}

.jp-DocumentSearch-button-content svg {
  width: 100%;
  height: 100%;
}

.jp-DocumentSearch-input-wrapper {
  border: var(--jp-border-width) solid var(--jp-border-color0);
  display: flex;
  background-color: var(--jp-layout-color0);
  margin: 2px;
}

.jp-DocumentSearch-input-wrapper:focus-within {
  border-color: var(--jp-cell-editor-active-border-color);
}

.jp-DocumentSearch-toggle-wrapper,
.jp-DocumentSearch-button-wrapper {
  all: initial;
  overflow: hidden;
  display: inline-block;
  border: none;
  box-sizing: border-box;
}

.jp-DocumentSearch-toggle-wrapper {
  width: 14px;
  height: 14px;
}

.jp-DocumentSearch-button-wrapper {
  width: var(--jp-private-document-search-button-height);
  height: var(--jp-private-document-search-button-height);
}

.jp-DocumentSearch-toggle-wrapper:focus,
.jp-DocumentSearch-button-wrapper:focus {
  outline: var(--jp-border-width) solid
    var(--jp-cell-editor-active-border-color);
  outline-offset: -1px;
}

.jp-DocumentSearch-toggle-wrapper,
.jp-DocumentSearch-button-wrapper,
.jp-DocumentSearch-button-content:focus {
  outline: none;
}

.jp-DocumentSearch-toggle-placeholder {
  width: 5px;
}

.jp-DocumentSearch-input-button::before {
  display: block;
  padding-top: 100%;
}

.jp-DocumentSearch-input-button-off {
  opacity: var(--jp-search-toggle-off-opacity);
}

.jp-DocumentSearch-input-button-off:hover {
  opacity: var(--jp-search-toggle-hover-opacity);
}

.jp-DocumentSearch-input-button-on {
  opacity: var(--jp-search-toggle-on-opacity);
}

.jp-DocumentSearch-index-counter {
  padding-left: 10px;
  padding-right: 10px;
  user-select: none;
  min-width: 35px;
  display: inline-block;
}

.jp-DocumentSearch-up-down-wrapper {
  display: inline-block;
  padding-right: 2px;
  margin-left: auto;
  white-space: nowrap;
}

.jp-DocumentSearch-spacer {
  margin-left: auto;
}

.jp-DocumentSearch-up-down-wrapper button {
  outline: 0;
  border: none;
  width: var(--jp-private-document-search-button-height);
  height: var(--jp-private-document-search-button-height);
  vertical-align: middle;
  margin: 1px 5px 2px;
}

.jp-DocumentSearch-up-down-button:hover {
  background-color: var(--jp-layout-color2);
}

.jp-DocumentSearch-up-down-button:active {
  background-color: var(--jp-layout-color3);
}

.jp-DocumentSearch-filter-button {
  border-radius: var(--jp-border-radius);
}

.jp-DocumentSearch-filter-button:hover {
  background-color: var(--jp-layout-color2);
}

.jp-DocumentSearch-filter-button-enabled {
  background-color: var(--jp-layout-color2);
}

.jp-DocumentSearch-filter-button-enabled:hover {
  background-color: var(--jp-layout-color3);
}

.jp-DocumentSearch-search-options {
  padding: 0 8px;
  margin-left: 3px;
  width: 100%;
  display: grid;
  justify-content: start;
  grid-template-columns: 1fr 1fr;
  align-items: center;
  justify-items: stretch;
}

.jp-DocumentSearch-search-filter-disabled {
  color: var(--jp-ui-font-color2);
}

.jp-DocumentSearch-search-filter {
  display: flex;
  align-items: center;
  user-select: none;
}

.jp-DocumentSearch-regex-error {
  color: var(--jp-error-color0);
}

.jp-DocumentSearch-replace-button-wrapper {
  overflow: hidden;
  display: inline-block;
  box-sizing: border-box;
  border: var(--jp-border-width) solid var(--jp-border-color0);
  margin: auto 2px;
  padding: 1px 4px;
  height: calc(var(--jp-private-document-search-button-height) + 2px);
}

.jp-DocumentSearch-replace-button-wrapper:focus {
  border: var(--jp-border-width) solid var(--jp-cell-editor-active-border-color);
}

.jp-DocumentSearch-replace-button {
  display: inline-block;
  text-align: center;
  cursor: pointer;
  box-sizing: border-box;
  color: var(--jp-ui-font-color1);

  /* height - 2 * (padding of wrapper) */
  line-height: calc(var(--jp-private-document-search-button-height) - 2px);
  width: 100%;
  height: 100%;
}

.jp-DocumentSearch-replace-button:focus {
  outline: none;
}

.jp-DocumentSearch-replace-wrapper-class {
  margin-left: 14px;
  display: flex;
}

.jp-DocumentSearch-replace-toggle {
  border: none;
  background-color: var(--jp-toolbar-background);
  border-radius: var(--jp-border-radius);
}

.jp-DocumentSearch-replace-toggle:hover {
  background-color: var(--jp-layout-color2);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.cm-editor {
  line-height: var(--jp-code-line-height);
  font-size: var(--jp-code-font-size);
  font-family: var(--jp-code-font-family);
  border: 0;
  border-radius: 0;
  height: auto;

  /* Changed to auto to autogrow */
}

.cm-editor pre {
  padding: 0 var(--jp-code-padding);
}

.jp-CodeMirrorEditor[data-type='inline'] .cm-dialog {
  background-color: var(--jp-layout-color0);
  color: var(--jp-content-font-color1);
}

.jp-CodeMirrorEditor {
  cursor: text;
}

/* When zoomed out 67% and 33% on a screen of 1440 width x 900 height */
@media screen and (min-width: 2138px) and (max-width: 4319px) {
  .jp-CodeMirrorEditor[data-type='inline'] .cm-cursor {
    border-left: var(--jp-code-cursor-width1) solid
      var(--jp-editor-cursor-color);
  }
}

/* When zoomed out less than 33% */
@media screen and (min-width: 4320px) {
  .jp-CodeMirrorEditor[data-type='inline'] .cm-cursor {
    border-left: var(--jp-code-cursor-width2) solid
      var(--jp-editor-cursor-color);
  }
}

.cm-editor.jp-mod-readOnly .cm-cursor {
  display: none;
}

.jp-CollaboratorCursor {
  border-left: 5px solid transparent;
  border-right: 5px solid transparent;
  border-top: none;
  border-bottom: 3px solid;
  background-clip: content-box;
  margin-left: -5px;
  margin-right: -5px;
}

.cm-searching,
.cm-searching span {
  /* `.cm-searching span`: we need to override syntax highlighting */
  background-color: var(--jp-search-unselected-match-background-color);
  color: var(--jp-search-unselected-match-color);
}

.cm-searching::selection,
.cm-searching span::selection {
  background-color: var(--jp-search-unselected-match-background-color);
  color: var(--jp-search-unselected-match-color);
}

.jp-current-match > .cm-searching,
.jp-current-match > .cm-searching span,
.cm-searching > .jp-current-match,
.cm-searching > .jp-current-match span {
  background-color: var(--jp-search-selected-match-background-color);
  color: var(--jp-search-selected-match-color);
}

.jp-current-match > .cm-searching::selection,
.cm-searching > .jp-current-match::selection,
.jp-current-match > .cm-searching span::selection {
  background-color: var(--jp-search-selected-match-background-color);
  color: var(--jp-search-selected-match-color);
}

.cm-trailingspace {
  background-image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAFCAYAAAB4ka1VAAAAsElEQVQIHQGlAFr/AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA7+r3zKmT0/+pk9P/7+r3zAAAAAAAAAAABAAAAAAAAAAA6OPzM+/q9wAAAAAA6OPzMwAAAAAAAAAAAgAAAAAAAAAAGR8NiRQaCgAZIA0AGR8NiQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQyoYJ/SY80UAAAAASUVORK5CYII=);
  background-position: center left;
  background-repeat: repeat-x;
}

.jp-CollaboratorCursor-hover {
  position: absolute;
  z-index: 1;
  transform: translateX(-50%);
  color: white;
  border-radius: 3px;
  padding-left: 4px;
  padding-right: 4px;
  padding-top: 1px;
  padding-bottom: 1px;
  text-align: center;
  font-size: var(--jp-ui-font-size1);
  white-space: nowrap;
}

.jp-CodeMirror-ruler {
  border-left: 1px dashed var(--jp-border-color2);
}

/* Styles for shared cursors (remote cursor locations and selected ranges) */
.jp-CodeMirrorEditor .cm-ySelectionCaret {
  position: relative;
  border-left: 1px solid black;
  margin-left: -1px;
  margin-right: -1px;
  box-sizing: border-box;
}

.jp-CodeMirrorEditor .cm-ySelectionCaret > .cm-ySelectionInfo {
  white-space: nowrap;
  position: absolute;
  top: -1.15em;
  padding-bottom: 0.05em;
  left: -1px;
  font-size: 0.95em;
  font-family: var(--jp-ui-font-family);
  font-weight: bold;
  line-height: normal;
  user-select: none;
  color: white;
  padding-left: 2px;
  padding-right: 2px;
  z-index: 101;
  transition: opacity 0.3s ease-in-out;
}

.jp-CodeMirrorEditor .cm-ySelectionInfo {
  transition-delay: 0.7s;
  opacity: 0;
}

.jp-CodeMirrorEditor .cm-ySelectionCaret:hover > .cm-ySelectionInfo {
  opacity: 1;
  transition-delay: 0s;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-MimeDocument {
  outline: none;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Variables
|----------------------------------------------------------------------------*/

:root {
  --jp-private-filebrowser-button-height: 28px;
  --jp-private-filebrowser-button-width: 48px;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-FileBrowser .jp-SidePanel-content {
  display: flex;
  flex-direction: column;
}

.jp-FileBrowser-toolbar.jp-Toolbar {
  flex-wrap: wrap;
  row-gap: 12px;
  border-bottom: none;
  height: auto;
  margin: 8px 12px 0;
  box-shadow: none;
  padding: 0;
  justify-content: flex-start;
}

.jp-FileBrowser-Panel {
  flex: 1 1 auto;
  display: flex;
  flex-direction: column;
}

.jp-BreadCrumbs {
  flex: 0 0 auto;
  margin: 8px 12px;
}

.jp-BreadCrumbs-item {
  margin: 0 2px;
  padding: 0 2px;
  border-radius: var(--jp-border-radius);
  cursor: pointer;
}

.jp-BreadCrumbs-item:hover {
  background-color: var(--jp-layout-color2);
}

.jp-BreadCrumbs-item:first-child {
  margin-left: 0;
}

.jp-BreadCrumbs-item.jp-mod-dropTarget {
  background-color: var(--jp-brand-color2);
  opacity: 0.7;
}

/*-----------------------------------------------------------------------------
| Buttons
|----------------------------------------------------------------------------*/

.jp-FileBrowser-toolbar > .jp-Toolbar-item {
  flex: 0 0 auto;
  padding-left: 0;
  padding-right: 2px;
  align-items: center;
  height: unset;
}

.jp-FileBrowser-toolbar > .jp-Toolbar-item .jp-ToolbarButtonComponent {
  width: 40px;
}

/*-----------------------------------------------------------------------------
| Other styles
|----------------------------------------------------------------------------*/

.jp-FileDialog.jp-mod-conflict input {
  color: var(--jp-error-color1);
}

.jp-FileDialog .jp-new-name-title {
  margin-top: 12px;
}

.jp-LastModified-hidden {
  display: none;
}

.jp-FileSize-hidden {
  display: none;
}

.jp-FileBrowser .lm-AccordionPanel > h3:first-child {
  display: none;
}

/*-----------------------------------------------------------------------------
| DirListing
|----------------------------------------------------------------------------*/

.jp-DirListing {
  flex: 1 1 auto;
  display: flex;
  flex-direction: column;
  outline: 0;
}

.jp-DirListing-header {
  flex: 0 0 auto;
  display: flex;
  flex-direction: row;
  align-items: center;
  overflow: hidden;
  border-top: var(--jp-border-width) solid var(--jp-border-color2);
  border-bottom: var(--jp-border-width) solid var(--jp-border-color1);
  box-shadow: var(--jp-toolbar-box-shadow);
  z-index: 2;
}

.jp-DirListing-headerItem {
  padding: 4px 12px 2px;
  font-weight: 500;
}

.jp-DirListing-headerItem:hover {
  background: var(--jp-layout-color2);
}

.jp-DirListing-headerItem.jp-id-name {
  flex: 1 0 84px;
}

.jp-DirListing-headerItem.jp-id-modified {
  flex: 0 0 112px;
  border-left: var(--jp-border-width) solid var(--jp-border-color2);
  text-align: right;
}

.jp-DirListing-headerItem.jp-id-filesize {
  flex: 0 0 75px;
  border-left: var(--jp-border-width) solid var(--jp-border-color2);
  text-align: right;
}

.jp-id-narrow {
  display: none;
  flex: 0 0 5px;
  padding: 4px;
  border-left: var(--jp-border-width) solid var(--jp-border-color2);
  text-align: right;
  color: var(--jp-border-color2);
}

.jp-DirListing-narrow .jp-id-narrow {
  display: block;
}

.jp-DirListing-narrow .jp-id-modified,
.jp-DirListing-narrow .jp-DirListing-itemModified {
  display: none;
}

.jp-DirListing-headerItem.jp-mod-selected {
  font-weight: 600;
}

/* increase specificity to override bundled default */
.jp-DirListing-content {
  flex: 1 1 auto;
  margin: 0;
  padding: 0;
  list-style-type: none;
  overflow: auto;
  background-color: var(--jp-layout-color1);
}

.jp-DirListing-content mark {
  color: var(--jp-ui-font-color0);
  background-color: transparent;
  font-weight: bold;
}

.jp-DirListing-content .jp-DirListing-item.jp-mod-selected mark {
  color: var(--jp-ui-inverse-font-color0);
}

/* Style the directory listing content when a user drops a file to upload */
.jp-DirListing.jp-mod-native-drop .jp-DirListing-content {
  outline: 5px dashed rgba(128, 128, 128, 0.5);
  outline-offset: -10px;
  cursor: copy;
}

.jp-DirListing-item {
  display: flex;
  flex-direction: row;
  align-items: center;
  padding: 4px 12px;
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.jp-DirListing-checkboxWrapper {
  /* Increases hit area of checkbox. */
  padding: 4px;
}

.jp-DirListing-header
  .jp-DirListing-checkboxWrapper
  + .jp-DirListing-headerItem {
  padding-left: 4px;
}

.jp-DirListing-content .jp-DirListing-checkboxWrapper {
  position: relative;
  left: -4px;
  margin: -4px 0 -4px -8px;
}

.jp-DirListing-checkboxWrapper.jp-mod-visible {
  visibility: visible;
}

/* For devices that support hovering, hide checkboxes until hovered, selected...
*/
@media (hover: hover) {
  .jp-DirListing-checkboxWrapper {
    visibility: hidden;
  }

  .jp-DirListing-item:hover .jp-DirListing-checkboxWrapper,
  .jp-DirListing-item.jp-mod-selected .jp-DirListing-checkboxWrapper {
    visibility: visible;
  }
}

.jp-DirListing-item[data-is-dot] {
  opacity: 75%;
}

.jp-DirListing-item.jp-mod-selected {
  color: var(--jp-ui-inverse-font-color1);
  background: var(--jp-brand-color1);
}

.jp-DirListing-item.jp-mod-dropTarget {
  background: var(--jp-brand-color3);
}

.jp-DirListing-item:hover:not(.jp-mod-selected) {
  background: var(--jp-layout-color2);
}

.jp-DirListing-itemIcon {
  flex: 0 0 20px;
  margin-right: 4px;
}

.jp-DirListing-itemText {
  flex: 1 0 64px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  user-select: none;
}

.jp-DirListing-itemText:focus {
  outline-width: 2px;
  outline-color: var(--jp-inverse-layout-color1);
  outline-style: solid;
  outline-offset: 1px;
}

.jp-DirListing-item.jp-mod-selected .jp-DirListing-itemText:focus {
  outline-color: var(--jp-layout-color1);
}

.jp-DirListing-itemModified {
  flex: 0 0 125px;
  text-align: right;
}

.jp-DirListing-itemFileSize {
  flex: 0 0 90px;
  text-align: right;
}

.jp-DirListing-editor {
  flex: 1 0 64px;
  outline: none;
  border: none;
  color: var(--jp-ui-font-color1);
  background-color: var(--jp-layout-color1);
}

.jp-DirListing-item.jp-mod-running .jp-DirListing-itemIcon::before {
  color: var(--jp-success-color1);
  content: '\25CF';
  font-size: 8px;
  position: absolute;
  left: -8px;
}

.jp-DirListing-item.jp-mod-running.jp-mod-selected
  .jp-DirListing-itemIcon::before {
  color: var(--jp-ui-inverse-font-color1);
}

.jp-DirListing-item.lm-mod-drag-image,
.jp-DirListing-item.jp-mod-selected.lm-mod-drag-image {
  font-size: var(--jp-ui-font-size1);
  padding-left: 4px;
  margin-left: 4px;
  width: 160px;
  background-color: var(--jp-ui-inverse-font-color2);
  box-shadow: var(--jp-elevation-z2);
  border-radius: 0;
  color: var(--jp-ui-font-color1);
  transform: translateX(-40%) translateY(-58%);
}

.jp-Document {
  min-width: 120px;
  min-height: 120px;
  outline: none;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Main OutputArea
| OutputArea has a list of Outputs
|----------------------------------------------------------------------------*/

.jp-OutputArea {
  overflow-y: auto;
}

.jp-OutputArea-child {
  display: table;
  table-layout: fixed;
  width: 100%;
  overflow: hidden;
}

.jp-OutputPrompt {
  width: var(--jp-cell-prompt-width);
  color: var(--jp-cell-outprompt-font-color);
  font-family: var(--jp-cell-prompt-font-family);
  padding: var(--jp-code-padding);
  letter-spacing: var(--jp-cell-prompt-letter-spacing);
  line-height: var(--jp-code-line-height);
  font-size: var(--jp-code-font-size);
  border: var(--jp-border-width) solid transparent;
  opacity: var(--jp-cell-prompt-opacity);

  /* Right align prompt text, don't wrap to handle large prompt numbers */
  text-align: right;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;

  /* Disable text selection */
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.jp-OutputArea-prompt {
  display: table-cell;
  vertical-align: top;
}

.jp-OutputArea-output {
  display: table-cell;
  width: 100%;
  height: auto;
  overflow: auto;
  user-select: text;
  -moz-user-select: text;
  -webkit-user-select: text;
  -ms-user-select: text;
}

.jp-OutputArea .jp-RenderedText {
  padding-left: 1ch;
}

/**
 * Prompt overlay.
 */

.jp-OutputArea-promptOverlay {
  position: absolute;
  top: 0;
  width: var(--jp-cell-prompt-width);
  height: 100%;
  opacity: 0.5;
}

.jp-OutputArea-promptOverlay:hover {
  background: var(--jp-layout-color2);
  box-shadow: inset 0 0 1px var(--jp-inverse-layout-color0);
  cursor: zoom-out;
}

.jp-mod-outputsScrolled .jp-OutputArea-promptOverlay:hover {
  cursor: zoom-in;
}

/**
 * Isolated output.
 */
.jp-OutputArea-output.jp-mod-isolated {
  width: 100%;
  display: block;
}

/*
When drag events occur, `lm-mod-override-cursor` is added to the body.
Because iframes steal all cursor events, the following two rules are necessary
to suppress pointer events while resize drags are occurring. There may be a
better solution to this problem.
*/
body.lm-mod-override-cursor .jp-OutputArea-output.jp-mod-isolated {
  position: relative;
}

body.lm-mod-override-cursor .jp-OutputArea-output.jp-mod-isolated::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: transparent;
}

/* pre */

.jp-OutputArea-output pre {
  border: none;
  margin: 0;
  padding: 0;
  overflow-x: auto;
  overflow-y: auto;
  word-break: break-all;
  word-wrap: break-word;
  white-space: pre-wrap;
}

/* tables */

.jp-OutputArea-output.jp-RenderedHTMLCommon table {
  margin-left: 0;
  margin-right: 0;
}

/* description lists */

.jp-OutputArea-output dl,
.jp-OutputArea-output dt,
.jp-OutputArea-output dd {
  display: block;
}

.jp-OutputArea-output dl {
  width: 100%;
  overflow: hidden;
  padding: 0;
  margin: 0;
}

.jp-OutputArea-output dt {
  font-weight: bold;
  float: left;
  width: 20%;
  padding: 0;
  margin: 0;
}

.jp-OutputArea-output dd {
  float: left;
  width: 80%;
  padding: 0;
  margin: 0;
}

.jp-TrimmedOutputs pre {
  background: var(--jp-layout-color3);
  font-size: calc(var(--jp-code-font-size) * 1.4);
  text-align: center;
  text-transform: uppercase;
}

/* Hide the gutter in case of
 *  - nested output areas (e.g. in the case of output widgets)
 *  - mirrored output areas
 */
.jp-OutputArea .jp-OutputArea .jp-OutputArea-prompt {
  display: none;
}

/* Hide empty lines in the output area, for instance due to cleared widgets */
.jp-OutputArea-prompt:empty {
  padding: 0;
  border: 0;
}

/*-----------------------------------------------------------------------------
| executeResult is added to any Output-result for the display of the object
| returned by a cell
|----------------------------------------------------------------------------*/

.jp-OutputArea-output.jp-OutputArea-executeResult {
  margin-left: 0;
  width: 100%;
}

/* Text output with the Out[] prompt needs a top padding to match the
 * alignment of the Out[] prompt itself.
 */
.jp-OutputArea-executeResult .jp-RenderedText.jp-OutputArea-output {
  padding-top: var(--jp-code-padding);
  border-top: var(--jp-border-width) solid transparent;
}

/*-----------------------------------------------------------------------------
| The Stdin output
|----------------------------------------------------------------------------*/

.jp-Stdin-prompt {
  color: var(--jp-content-font-color0);
  padding-right: var(--jp-code-padding);
  vertical-align: baseline;
  flex: 0 0 auto;
}

.jp-Stdin-input {
  font-family: var(--jp-code-font-family);
  font-size: inherit;
  color: inherit;
  background-color: inherit;
  width: 42%;
  min-width: 200px;

  /* make sure input baseline aligns with prompt */
  vertical-align: baseline;

  /* padding + margin = 0.5em between prompt and cursor */
  padding: 0 0.25em;
  margin: 0 0.25em;
  flex: 0 0 70%;
}

.jp-Stdin-input::placeholder {
  opacity: 0;
}

.jp-Stdin-input:focus {
  box-shadow: none;
}

.jp-Stdin-input:focus::placeholder {
  opacity: 1;
}

/*-----------------------------------------------------------------------------
| Output Area View
|----------------------------------------------------------------------------*/

.jp-LinkedOutputView .jp-OutputArea {
  height: 100%;
  display: block;
}

.jp-LinkedOutputView .jp-OutputArea-output:only-child {
  height: 100%;
}

/*-----------------------------------------------------------------------------
| Printing
|----------------------------------------------------------------------------*/

@media print {
  .jp-OutputArea-child {
    break-inside: avoid-page;
  }
}

/*-----------------------------------------------------------------------------
| Mobile
|----------------------------------------------------------------------------*/
@media only screen and (max-width: 760px) {
  .jp-OutputPrompt {
    display: table-row;
    text-align: left;
  }

  .jp-OutputArea-child .jp-OutputArea-output {
    display: table-row;
    margin-left: var(--jp-notebook-padding);
  }
}

/* Trimmed outputs warning */
.jp-TrimmedOutputs > a {
  margin: 10px;
  text-decoration: none;
  cursor: pointer;
}

.jp-TrimmedOutputs > a:hover {
  text-decoration: none;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Table of Contents
|----------------------------------------------------------------------------*/

:root {
  --jp-private-toc-active-width: 4px;
}

.jp-TableOfContents {
  display: flex;
  flex-direction: column;
  background: var(--jp-layout-color1);
  color: var(--jp-ui-font-color1);
  font-size: var(--jp-ui-font-size1);
  height: 100%;
}

.jp-TableOfContents-placeholder {
  text-align: center;
}

.jp-TableOfContents-placeholderContent {
  color: var(--jp-content-font-color2);
  padding: 8px;
}

.jp-TableOfContents-placeholderContent > h3 {
  margin-bottom: var(--jp-content-heading-margin-bottom);
}

.jp-TableOfContents .jp-SidePanel-content {
  overflow-y: auto;
}

.jp-TableOfContents-tree {
  margin: 4px;
}

.jp-TableOfContents ol {
  list-style-type: none;
}

/* stylelint-disable-next-line selector-max-type */
.jp-TableOfContents li > ol {
  /* Align left border with triangle icon center */
  padding-left: 11px;
}

.jp-TableOfContents-content {
  /* left margin for the active heading indicator */
  margin: 0 0 0 var(--jp-private-toc-active-width);
  padding: 0;
  background-color: var(--jp-layout-color1);
}

.jp-tocItem {
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

.jp-tocItem-heading {
  display: flex;
  cursor: pointer;
}

.jp-tocItem-heading:hover {
  background-color: var(--jp-layout-color2);
}

.jp-tocItem-content {
  display: block;
  padding: 4px 0;
  white-space: nowrap;
  text-overflow: ellipsis;
  overflow-x: hidden;
}

.jp-tocItem-collapser {
  height: 20px;
  margin: 2px 2px 0;
  padding: 0;
  background: none;
  border: none;
  cursor: pointer;
}

.jp-tocItem-collapser:hover {
  background-color: var(--jp-layout-color3);
}

/* Active heading indicator */

.jp-tocItem-heading::before {
  content: ' ';
  background: transparent;
  width: var(--jp-private-toc-active-width);
  height: 24px;
  position: absolute;
  left: 0;
  border-radius: var(--jp-border-radius);
}

.jp-tocItem-heading.jp-tocItem-active::before {
  background-color: var(--jp-brand-color1);
}

.jp-tocItem-heading:hover.jp-tocItem-active::before {
  background: var(--jp-brand-color0);
  opacity: 1;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

.jp-Collapser {
  flex: 0 0 var(--jp-cell-collapser-width);
  padding: 0;
  margin: 0;
  border: none;
  outline: none;
  background: transparent;
  border-radius: var(--jp-border-radius);
  opacity: 1;
}

.jp-Collapser-child {
  display: block;
  width: 100%;
  box-sizing: border-box;

  /* height: 100% doesn't work because the height of its parent is computed from content */
  position: absolute;
  top: 0;
  bottom: 0;
}

/*-----------------------------------------------------------------------------
| Printing
|----------------------------------------------------------------------------*/

/*
Hiding collapsers in print mode.

Note: input and output wrappers have "display: block" propery in print mode.
*/

@media print {
  .jp-Collapser {
    display: none;
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Header/Footer
|----------------------------------------------------------------------------*/

/* Hidden by zero height by default */
.jp-CellHeader,
.jp-CellFooter {
  height: 0;
  width: 100%;
  padding: 0;
  margin: 0;
  border: none;
  outline: none;
  background: transparent;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Input
|----------------------------------------------------------------------------*/

/* All input areas */
.jp-InputArea {
  display: table;
  table-layout: fixed;
  width: 100%;
  overflow: hidden;
}

.jp-InputArea-editor {
  display: table-cell;
  overflow: hidden;
  vertical-align: top;

  /* This is the non-active, default styling */
  border: var(--jp-border-width) solid var(--jp-cell-editor-border-color);
  border-radius: 0;
  background: var(--jp-cell-editor-background);
}

.jp-InputPrompt {
  display: table-cell;
  vertical-align: top;
  width: var(--jp-cell-prompt-width);
  color: var(--jp-cell-inprompt-font-color);
  font-family: var(--jp-cell-prompt-font-family);
  padding: var(--jp-code-padding);
  letter-spacing: var(--jp-cell-prompt-letter-spacing);
  opacity: var(--jp-cell-prompt-opacity);
  line-height: var(--jp-code-line-height);
  font-size: var(--jp-code-font-size);
  border: var(--jp-border-width) solid transparent;

  /* Right align prompt text, don't wrap to handle large prompt numbers */
  text-align: right;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;

  /* Disable text selection */
  -webkit-user-select: none;
  -moz-user-select: none;
  -ms-user-select: none;
  user-select: none;
}

/*-----------------------------------------------------------------------------
| Mobile
|----------------------------------------------------------------------------*/
@media only screen and (max-width: 760px) {
  .jp-InputArea-editor {
    display: table-row;
    margin-left: var(--jp-notebook-padding);
  }

  .jp-InputPrompt {
    display: table-row;
    text-align: left;
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Placeholder
|----------------------------------------------------------------------------*/

.jp-Placeholder {
  display: table;
  table-layout: fixed;
  width: 100%;
}

.jp-Placeholder-prompt {
  display: table-cell;
  box-sizing: border-box;
}

.jp-Placeholder-content {
  display: table-cell;
  padding: 4px 6px;
  border: 1px solid transparent;
  border-radius: 0;
  background: none;
  box-sizing: border-box;
  cursor: pointer;
}

.jp-Placeholder-contentContainer {
  display: flex;
}

.jp-Placeholder-content:hover,
.jp-InputPlaceholder > .jp-Placeholder-content:hover {
  border-color: var(--jp-layout-color3);
}

.jp-Placeholder-content .jp-MoreHorizIcon {
  width: 32px;
  height: 16px;
  border: 1px solid transparent;
  border-radius: var(--jp-border-radius);
}

.jp-Placeholder-content .jp-MoreHorizIcon:hover {
  border: 1px solid var(--jp-border-color1);
  box-shadow: 0 0 2px 0 rgba(0, 0, 0, 0.25);
  background-color: var(--jp-layout-color0);
}

.jp-PlaceholderText {
  white-space: nowrap;
  overflow-x: hidden;
  color: var(--jp-inverse-layout-color3);
  font-family: var(--jp-code-font-family);
}

.jp-InputPlaceholder > .jp-Placeholder-content {
  border-color: var(--jp-cell-editor-border-color);
  background: var(--jp-cell-editor-background);
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Private CSS variables
|----------------------------------------------------------------------------*/

:root {
  --jp-private-cell-scrolling-output-offset: 5px;
}

/*-----------------------------------------------------------------------------
| Cell
|----------------------------------------------------------------------------*/

.jp-Cell {
  padding: var(--jp-cell-padding);
  margin: 0;
  border: none;
  outline: none;
  background: transparent;
}

/*-----------------------------------------------------------------------------
| Common input/output
|----------------------------------------------------------------------------*/

.jp-Cell-inputWrapper,
.jp-Cell-outputWrapper {
  display: flex;
  flex-direction: row;
  padding: 0;
  margin: 0;

  /* Added to reveal the box-shadow on the input and output collapsers. */
  overflow: visible;
}

/* Only input/output areas inside cells */
.jp-Cell-inputArea,
.jp-Cell-outputArea {
  flex: 1 1 auto;
}

/*-----------------------------------------------------------------------------
| Collapser
|----------------------------------------------------------------------------*/

/* Make the output collapser disappear when there is not output, but do so
 * in a manner that leaves it in the layout and preserves its width.
 */
.jp-Cell.jp-mod-noOutputs .jp-Cell-outputCollapser {
  border: none !important;
  background: transparent !important;
}

.jp-Cell:not(.jp-mod-noOutputs) .jp-Cell-outputCollapser {
  min-height: var(--jp-cell-collapser-min-height);
}

/*-----------------------------------------------------------------------------
| Output
|----------------------------------------------------------------------------*/

/* Put a space between input and output when there IS output */
.jp-Cell:not(.jp-mod-noOutputs) .jp-Cell-outputWrapper {
  margin-top: 5px;
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-Cell-outputArea {
  overflow-y: auto;
  max-height: 24em;
  margin-left: var(--jp-private-cell-scrolling-output-offset);
  resize: vertical;
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-Cell-outputArea[style*='height'] {
  max-height: unset;
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-Cell-outputArea::after {
  content: ' ';
  box-shadow: inset 0 0 6px 2px rgb(0 0 0 / 30%);
  width: 100%;
  height: 100%;
  position: sticky;
  bottom: 0;
  top: 0;
  margin-top: -50%;
  float: left;
  display: block;
  pointer-events: none;
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-OutputArea-child {
  padding-top: 6px;
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-OutputArea-prompt {
  width: calc(
    var(--jp-cell-prompt-width) - var(--jp-private-cell-scrolling-output-offset)
  );
}

.jp-CodeCell.jp-mod-outputsScrolled .jp-OutputArea-promptOverlay {
  left: calc(-1 * var(--jp-private-cell-scrolling-output-offset));
}

/*-----------------------------------------------------------------------------
| CodeCell
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| MarkdownCell
|----------------------------------------------------------------------------*/

.jp-MarkdownOutput {
  display: table-cell;
  width: 100%;
  margin-top: 0;
  margin-bottom: 0;
  padding-left: var(--jp-code-padding);
}

.jp-MarkdownOutput.jp-RenderedHTMLCommon {
  overflow: auto;
}

/* collapseHeadingButton (show always if hiddenCellsButton is _not_ shown) */
.jp-collapseHeadingButton {
  display: flex;
  min-height: var(--jp-cell-collapser-min-height);
  font-size: var(--jp-code-font-size);
  position: absolute;
  background-color: transparent;
  background-size: 25px;
  background-repeat: no-repeat;
  background-position-x: center;
  background-position-y: top;
  background-image: var(--jp-icon-caret-down);
  right: 0;
  top: 0;
  bottom: 0;
}

.jp-collapseHeadingButton.jp-mod-collapsed {
  background-image: var(--jp-icon-caret-right);
}

/*
 set the container font size to match that of content
 so that the nested collapse buttons have the right size
*/
.jp-MarkdownCell .jp-InputPrompt {
  font-size: var(--jp-content-font-size1);
}

/*
  Align collapseHeadingButton with cell top header
  The font sizes are identical to the ones in packages/rendermime/style/base.css
*/
.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='1'] {
  font-size: var(--jp-content-font-size5);
  background-position-y: calc(0.3 * var(--jp-content-font-size5));
}

.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='2'] {
  font-size: var(--jp-content-font-size4);
  background-position-y: calc(0.3 * var(--jp-content-font-size4));
}

.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='3'] {
  font-size: var(--jp-content-font-size3);
  background-position-y: calc(0.3 * var(--jp-content-font-size3));
}

.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='4'] {
  font-size: var(--jp-content-font-size2);
  background-position-y: calc(0.3 * var(--jp-content-font-size2));
}

.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='5'] {
  font-size: var(--jp-content-font-size1);
  background-position-y: top;
}

.jp-mod-rendered .jp-collapseHeadingButton[data-heading-level='6'] {
  font-size: var(--jp-content-font-size0);
  background-position-y: top;
}

/* collapseHeadingButton (show only on (hover,active) if hiddenCellsButton is shown) */
.jp-Notebook.jp-mod-showHiddenCellsButton .jp-collapseHeadingButton {
  display: none;
}

.jp-Notebook.jp-mod-showHiddenCellsButton
  :is(.jp-MarkdownCell:hover, .jp-mod-active)
  .jp-collapseHeadingButton {
  display: flex;
}

/* showHiddenCellsButton (only show if jp-mod-showHiddenCellsButton is set, which
is a consequence of the showHiddenCellsButton option in Notebook Settings)*/
.jp-Notebook.jp-mod-showHiddenCellsButton .jp-showHiddenCellsButton {
  margin-left: calc(var(--jp-cell-prompt-width) + 2 * var(--jp-code-padding));
  margin-top: var(--jp-code-padding);
  border: 1px solid var(--jp-border-color2);
  background-color: var(--jp-border-color3) !important;
  color: var(--jp-content-font-color0) !important;
  display: flex;
}

.jp-Notebook.jp-mod-showHiddenCellsButton .jp-showHiddenCellsButton:hover {
  background-color: var(--jp-border-color2) !important;
}

.jp-showHiddenCellsButton {
  display: none;
}

/*-----------------------------------------------------------------------------
| Printing
|----------------------------------------------------------------------------*/

/*
Using block instead of flex to allow the use of the break-inside CSS property for
cell outputs.
*/

@media print {
  .jp-Cell-inputWrapper,
  .jp-Cell-outputWrapper {
    display: block;
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Variables
|----------------------------------------------------------------------------*/

:root {
  --jp-notebook-toolbar-padding: 2px 5px 2px 2px;
}

/*-----------------------------------------------------------------------------

/*-----------------------------------------------------------------------------
| Styles
|----------------------------------------------------------------------------*/

.jp-NotebookPanel-toolbar {
  padding: var(--jp-notebook-toolbar-padding);

  /* disable paint containment from lumino 2.0 default strict CSS containment */
  contain: style size !important;
}

.jp-Toolbar-item.jp-Notebook-toolbarCellType .jp-select-wrapper.jp-mod-focused {
  border: none;
  box-shadow: none;
}

.jp-Notebook-toolbarCellTypeDropdown select {
  height: 24px;
  font-size: var(--jp-ui-font-size1);
  line-height: 14px;
  border-radius: 0;
  display: block;
}

.jp-Notebook-toolbarCellTypeDropdown span {
  top: 5px !important;
}

.jp-Toolbar-responsive-popup {
  position: absolute;
  height: fit-content;
  display: flex;
  flex-direction: row;
  flex-wrap: wrap;
  justify-content: flex-end;
  border-bottom: var(--jp-border-width) solid var(--jp-toolbar-border-color);
  box-shadow: var(--jp-toolbar-box-shadow);
  background: var(--jp-toolbar-background);
  min-height: var(--jp-toolbar-micro-height);
  padding: var(--jp-notebook-toolbar-padding);
  z-index: 1;
  right: 0;
  top: 0;
}

.jp-Toolbar > .jp-Toolbar-responsive-opener {
  margin-left: auto;
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Variables
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------

/*-----------------------------------------------------------------------------
| Styles
|----------------------------------------------------------------------------*/

.jp-Notebook-ExecutionIndicator {
  position: relative;
  display: inline-block;
  height: 100%;
  z-index: 9997;
}

.jp-Notebook-ExecutionIndicator-tooltip {
  visibility: hidden;
  height: auto;
  width: max-content;
  width: -moz-max-content;
  background-color: var(--jp-layout-color2);
  color: var(--jp-ui-font-color1);
  text-align: justify;
  border-radius: 6px;
  padding: 0 5px;
  position: fixed;
  display: table;
}

.jp-Notebook-ExecutionIndicator-tooltip.up {
  transform: translateX(-50%) translateY(-100%) translateY(-32px);
}

.jp-Notebook-ExecutionIndicator-tooltip.down {
  transform: translateX(calc(-100% + 16px)) translateY(5px);
}

.jp-Notebook-ExecutionIndicator-tooltip.hidden {
  display: none;
}

.jp-Notebook-ExecutionIndicator:hover .jp-Notebook-ExecutionIndicator-tooltip {
  visibility: visible;
}

.jp-Notebook-ExecutionIndicator span {
  font-size: var(--jp-ui-font-size1);
  font-family: var(--jp-ui-font-family);
  color: var(--jp-ui-font-color1);
  line-height: 24px;
  display: block;
}

.jp-Notebook-ExecutionIndicator-progress-bar {
  display: flex;
  justify-content: center;
  height: 100%;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

/*
 * Execution indicator
 */
.jp-tocItem-content::after {
  content: '';

  /* Must be identical to form a circle */
  width: 12px;
  height: 12px;
  background: none;
  border: none;
  position: absolute;
  right: 0;
}

.jp-tocItem-content[data-running='0']::after {
  border-radius: 50%;
  border: var(--jp-border-width) solid var(--jp-inverse-layout-color3);
  background: none;
}

.jp-tocItem-content[data-running='1']::after {
  border-radius: 50%;
  border: var(--jp-border-width) solid var(--jp-inverse-layout-color3);
  background-color: var(--jp-inverse-layout-color3);
}

.jp-tocItem-content[data-running='0'],
.jp-tocItem-content[data-running='1'] {
  margin-right: 12px;
}

/*
 * Copyright (c) Jupyter Development Team.
 * Distributed under the terms of the Modified BSD License.
 */

.jp-Notebook-footer {
  height: 27px;
  margin-left: calc(
    var(--jp-cell-prompt-width) + var(--jp-cell-collapser-width) +
      var(--jp-cell-padding)
  );
  width: calc(
    100% -
      (
        var(--jp-cell-prompt-width) + var(--jp-cell-collapser-width) +
          var(--jp-cell-padding) + var(--jp-cell-padding)
      )
  );
  border: var(--jp-border-width) solid var(--jp-cell-editor-border-color);
  color: var(--jp-ui-font-color3);
  margin-top: 6px;
  background: none;
  cursor: pointer;
}

.jp-Notebook-footer:focus {
  border-color: var(--jp-cell-editor-active-border-color);
}

/* For devices that support hovering, hide footer until hover */
@media (hover: hover) {
  .jp-Notebook-footer {
    opacity: 0;
  }

  .jp-Notebook-footer:focus,
  .jp-Notebook-footer:hover {
    opacity: 1;
  }
}

/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| Imports
|----------------------------------------------------------------------------*/

/*-----------------------------------------------------------------------------
| CSS variables
|----------------------------------------------------------------------------*/

:root {
  --jp-side-by-side-output-size: 1fr;
  --jp-side-by-side-resized-cell: var(--jp-side-by-side-output-size);
  --jp-private-notebook-dragImage-width: 304px;
  --jp-private-notebook-dragImage-height: 36px;
  --jp-private-notebook-selected-color: var(--md-blue-400);
  --jp-private-notebook-active-color: var(--md-green-400);
}

/*-----------------------------------------------------------------------------
| Notebook
|----------------------------------------------------------------------------*/

/* stylelint-disable selector-max-class */

.jp-NotebookPanel {
  display: block;
  height: 100%;
}

.jp-NotebookPanel.jp-Document {
  min-width: 240px;
  min-height: 120px;
}

.jp-Notebook {
  padding: var(--jp-notebook-padding);
  outline: none;
  overflow: auto;
  background: var(--jp-layout-color0);
}

.jp-Notebook.jp-mod-scrollPastEnd::after {
  display: block;
  content: '';
  min-height: var(--jp-notebook-scroll-padding);
}

.jp-MainAreaWidget-ContainStrict .jp-Notebook * {
  contain: strict;
}

.jp-Notebook .jp-Cell {
  overflow: visible;
}

.jp-Notebook .jp-Cell .jp-InputPrompt {
  cursor: move;
}

/*-----------------------------------------------------------------------------
| Notebook state related styling
|
| The notebook and cells each have states, here are the possibilities:
|
| - Notebook
|   - Command
|   - Edit
| - Cell
|   - None
|   - Active (only one can be active)
|   - Selected (the cells actions are applied to)
|   - Multiselected (when multiple selected, the cursor)
|   - No outputs
|----------------------------------------------------------------------------*/

/* Command or edit modes */

.jp-Notebook .jp-Cell:not(.jp-mod-active) .jp-InputPrompt {
  opacity: var(--jp-cell-prompt-not-active-opacity);
  color: var(--jp-cell-prompt-not-active-font-color);
}

.jp-Notebook .jp-Cell:not(.jp-mod-active) .jp-OutputPrompt {
  opacity: var(--jp-cell-prompt-not-active-opacity);
  color: var(--jp-cell-prompt-not-active-font-color);
}

/* cell is active */
.jp-Notebook .jp-Cell.jp-mod-active .jp-Collapser {
  background: var(--jp-brand-color1);
}

/* cell is dirty */
.jp-Notebook .jp-Cell.jp-mod-dirty .jp-InputPrompt {
  color: var(--jp-warn-color1);
}

.jp-Notebook .jp-Cell.jp-mod-dirty .jp-InputPrompt::before {
  color: var(--jp-warn-color1);
  content: '•';
}

.jp-Notebook .jp-Cell.jp-mod-active.jp-mod-dirty .jp-Collapser {
  background: var(--jp-warn-color1);
}

/* collapser is hovered */
.jp-Notebook .jp-Cell .jp-Collapser:hover {
  box-shadow: var(--jp-elevation-z2);
  background: var(--jp-brand-color1);
  opacity: var(--jp-cell-collapser-not-active-hover-opacity);
}

/* cell is active and collapser is hovered */
.jp-Notebook .jp-Cell.jp-mod-active .jp-Collapser:hover {
  background: var(--jp-brand-color0);
  opacity: 1;
}

/* Command mode */

.jp-Notebook.jp-mod-commandMode .jp-Cell.jp-mod-selected {
  background: var(--jp-notebook-multiselected-color);
}

.jp-Notebook.jp-mod-commandMode
  .jp-Cell.jp-mod-active.jp-mod-selected:not(.jp-mod-multiSelected) {
  background: transparent;
}

/* Edit mode */

.jp-Notebook.jp-mod-editMode .jp-Cell.jp-mod-active .jp-InputArea-editor {
  border: var(--jp-border-width) solid var(--jp-cell-editor-active-border-color);
  box-shadow: var(--jp-input-box-shadow);
  background-color: var(--jp-cell-editor-active-background);
}

/*-----------------------------------------------------------------------------
| Notebook drag and drop
|----------------------------------------------------------------------------*/

.jp-Notebook-cell.jp-mod-dropSource {
  opacity: 0.5;
}

.jp-Notebook-cell.jp-mod-dropTarget,
.jp-Notebook.jp-mod-commandMode
  .jp-Notebook-cell.jp-mod-active.jp-mod-selected.jp-mod-dropTarget {
  border-top-color: var(--jp-private-notebook-selected-color);
  border-top-style: solid;
  border-top-width: 2px;
}

.jp-dragImage {
  display: block;
  flex-direction: row;
  width: var(--jp-private-notebook-dragImage-width);
  height: var(--jp-private-notebook-dragImage-height);
  border: var(--jp-border-width) solid var(--jp-cell-editor-border-color);
  background: var(--jp-cell-editor-background);
  overflow: visible;
}

.jp-dragImage-singlePrompt {
  box-shadow: 2px 2px 4px 0 rgba(0, 0, 0, 0.12);
}

.jp-dragImage .jp-dragImage-content {
  flex: 1 1 auto;
  z-index: 2;
  font-size: var(--jp-code-font-size);
  font-family: var(--jp-code-font-family);
  line-height: var(--jp-code-line-height);
  padding: var(--jp-code-padding);
  border: var(--jp-border-width) solid var(--jp-cell-editor-border-color);
  background: var(--jp-cell-editor-background-color);
  color: var(--jp-content-font-color3);
  text-align: left;
  margin: 4px 4px 4px 0;
}

.jp-dragImage .jp-dragImage-prompt {
  flex: 0 0 auto;
  min-width: 36px;
  color: var(--jp-cell-inprompt-font-color);
  padding: var(--jp-code-padding);
  padding-left: 12px;
  font-family: var(--jp-cell-prompt-font-family);
  letter-spacing: var(--jp-cell-prompt-letter-spacing);
  line-height: 1.9;
  font-size: var(--jp-code-font-size);
  border: var(--jp-border-width) solid transparent;
}

.jp-dragImage-multipleBack {
  z-index: -1;
  position: absolute;
  height: 32px;
  width: 300px;
  top: 8px;
  left: 8px;
  background: var(--jp-layout-color2);
  border: var(--jp-border-width) solid var(--jp-input-border-color);
  box-shadow: 2px 2px 4px 0 rgba(0, 0, 0, 0.12);
}

/*-----------------------------------------------------------------------------
| Cell toolbar
|----------------------------------------------------------------------------*/

.jp-NotebookTools {
  display: block;
  min-width: var(--jp-sidebar-min-width);
  color: var(--jp-ui-font-color1);
  background: var(--jp-layout-color1);

  /* This is needed so that all font sizing of children done in ems is
    * relative to this base size */
  font-size: var(--jp-ui-font-size1);
  overflow: auto;
}

.jp-ActiveCellTool {
  padding: 12px 0;
  display: flex;
}

.jp-ActiveCellTool-Content {
  flex: 1 1 auto;
}

.jp-ActiveCellTool .jp-ActiveCellTool-CellContent {
  background: var(--jp-cell-editor-background);
  border: var(--jp-border-width) solid var(--jp-cell-editor-border-color);
  border-radius: 0;
  min-height: 29px;
}

.jp-ActiveCellTool .jp-InputPrompt {
  min-width: calc(var(--jp-cell-prompt-width) * 0.75);
}

.jp-ActiveCellTool-CellContent > pre {
  padding: 5px 4px;
  margin: 0;
  white-space: normal;
}

.jp-MetadataEditorTool {
  flex-direction: column;
  padding: 12px 0;
}

.jp-RankedPanel > :not(:first-child) {
  margin-top: 12px;
}

.jp-KeySelector select.jp-mod-styled {
  font-size: var(--jp-ui-font-size1);
  color: var(--jp-ui-font-color0);
  border: var(--jp-border-width) solid var(--jp-border-color1);
}

.jp-KeySelector label,
.jp-MetadataEditorTool label,
.jp-NumberSetter label {
  line-height: 1.4;
}

.jp-NotebookTools .jp-select-wrapper {
  margin-top: 4px;
  margin-bottom: 0;
}

.jp-NumberSetter input {
  width: 100%;
  margin-top: 4px;
}

.jp-NotebookTools .jp-Collapse {
  margin-top: 16px;
}

/*-----------------------------------------------------------------------------
| Presentation Mode (.jp-mod-presentationMode)
|----------------------------------------------------------------------------*/

.jp-mod-presentationMode .jp-Notebook {
  --jp-content-font-size1: var(--jp-content-presentation-font-size1);
  --jp-code-font-size: var(--jp-code-presentation-font-size);
}

.jp-mod-presentationMode .jp-Notebook .jp-Cell .jp-InputPrompt,
.jp-mod-presentationMode .jp-Notebook .jp-Cell .jp-OutputPrompt {
  flex: 0 0 110px;
}

/*-----------------------------------------------------------------------------
| Side-by-side Mode (.jp-mod-sideBySide)
|----------------------------------------------------------------------------*/
.jp-mod-sideBySide.jp-Notebook .jp-Notebook-cell {
  margin-top: 3em;
  margin-bottom: 3em;
  margin-left: 5%;
  margin-right: 5%;
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell {
  display: grid;
  grid-template-columns: minmax(0, 1fr) min-content minmax(
      0,
      var(--jp-side-by-side-output-size)
    );
  grid-template-rows: auto minmax(0, 1fr) auto;
  grid-template-areas:
    'header header header'
    'input handle output'
    'footer footer footer';
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell.jp-mod-resizedCell {
  grid-template-columns: minmax(0, 1fr) min-content minmax(
      0,
      var(--jp-side-by-side-resized-cell)
    );
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-CellHeader {
  grid-area: header;
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-Cell-inputWrapper {
  grid-area: input;
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-Cell-outputWrapper {
  /* overwrite the default margin (no vertical separation needed in side by side move */
  margin-top: 0;
  grid-area: output;
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-CellFooter {
  grid-area: footer;
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-CellResizeHandle {
  grid-area: handle;
  user-select: none;
  display: block;
  height: 100%;
  cursor: ew-resize;
  padding: 0 var(--jp-cell-padding);
}

.jp-mod-sideBySide.jp-Notebook .jp-CodeCell .jp-CellResizeHandle::after {
  content: '';
  display: block;
  background: var(--jp-border-color2);
  height: 100%;
  width: 5px;
}

.jp-mod-sideBySide.jp-Notebook
  .jp-CodeCell.jp-mod-resizedCell
  .jp-CellResizeHandle::after {
  background: var(--jp-border-color0);
}

.jp-CellResizeHandle {
  display: none;
}

/*-----------------------------------------------------------------------------
| Placeholder
|----------------------------------------------------------------------------*/

.jp-Cell-Placeholder {
  padding-left: 55px;
}

.jp-Cell-Placeholder-wrapper {
  background: #fff;
  border: 1px solid;
  border-color: #e5e6e9 #dfe0e4 #d0d1d5;
  border-radius: 4px;
  -webkit-border-radius: 4px;
  margin: 10px 15px;
}

.jp-Cell-Placeholder-wrapper-inner {
  padding: 15px;
  position: relative;
}

.jp-Cell-Placeholder-wrapper-body {
  background-repeat: repeat;
  background-size: 50% auto;
}

.jp-Cell-Placeholder-wrapper-body div {
  background: #f6f7f8;
  background-image: -webkit-linear-gradient(
    left,
    #f6f7f8 0%,
    #edeef1 20%,
    #f6f7f8 40%,
    #f6f7f8 100%
  );
  background-repeat: no-repeat;
  background-size: 800px 104px;
  height: 104px;
  position: absolute;
  right: 15px;
  left: 15px;
  top: 15px;
}

div.jp-Cell-Placeholder-h1 {
  top: 20px;
  height: 20px;
  left: 15px;
  width: 150px;
}

div.jp-Cell-Placeholder-h2 {
  left: 15px;
  top: 50px;
  height: 10px;
  width: 100px;
}

div.jp-Cell-Placeholder-content-1,
div.jp-Cell-Placeholder-content-2,
div.jp-Cell-Placeholder-content-3 {
  left: 15px;
  right: 15px;
  height: 10px;
}

div.jp-Cell-Placeholder-content-1 {
  top: 100px;
}

div.jp-Cell-Placeholder-content-2 {
  top: 120px;
}

div.jp-Cell-Placeholder-content-3 {
  top: 140px;
}

</style>
<style type="text/css">
/*-----------------------------------------------------------------------------
| Copyright (c) Jupyter Development Team.
| Distributed under the terms of the Modified BSD License.
|----------------------------------------------------------------------------*/

/*
The following CSS variables define the main, public API for styling JupyterLab.
These variables should be used by all plugins wherever possible. In other
words, plugins should not define custom colors, sizes, etc unless absolutely
necessary. This enables users to change the visual theme of JupyterLab
by changing these variables.

Many variables appear in an ordered sequence (0,1,2,3). These sequences
are designed to work well together, so for example, `--jp-border-color1` should
be used with `--jp-layout-color1`. The numbers have the following meanings:

* 0: super-primary, reserved for special emphasis
* 1: primary, most important under normal situations
* 2: secondary, next most important under normal situations
* 3: tertiary, next most important under normal situations

Throughout JupyterLab, we are mostly following principles from Google's
Material Design when selecting colors. We are not, however, following
all of MD as it is not optimized for dense, information rich UIs.
*/

:root {
  /* Elevation
   *
   * We style box-shadows using Material Design's idea of elevation. These particular numbers are taken from here:
   *
   * https://github.com/material-components/material-components-web
   * https://material-components-web.appspot.com/elevation.html
   */

  --jp-shadow-base-lightness: 0;
  --jp-shadow-umbra-color: rgba(
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    0.2
  );
  --jp-shadow-penumbra-color: rgba(
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    0.14
  );
  --jp-shadow-ambient-color: rgba(
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    var(--jp-shadow-base-lightness),
    0.12
  );
  --jp-elevation-z0: none;
  --jp-elevation-z1: 0 2px 1px -1px var(--jp-shadow-umbra-color),
    0 1px 1px 0 var(--jp-shadow-penumbra-color),
    0 1px 3px 0 var(--jp-shadow-ambient-color);
  --jp-elevation-z2: 0 3px 1px -2px var(--jp-shadow-umbra-color),
    0 2px 2px 0 var(--jp-shadow-penumbra-color),
    0 1px 5px 0 var(--jp-shadow-ambient-color);
  --jp-elevation-z4: 0 2px 4px -1px var(--jp-shadow-umbra-color),
    0 4px 5px 0 var(--jp-shadow-penumbra-color),
    0 1px 10px 0 var(--jp-shadow-ambient-color);
  --jp-elevation-z6: 0 3px 5px -1px var(--jp-shadow-umbra-color),
    0 6px 10px 0 var(--jp-shadow-penumbra-color),
    0 1px 18px 0 var(--jp-shadow-ambient-color);
  --jp-elevation-z8: 0 5px 5px -3px var(--jp-shadow-umbra-color),
    0 8px 10px 1px var(--jp-shadow-penumbra-color),
    0 3px 14px 2px var(--jp-shadow-ambient-color);
  --jp-elevation-z12: 0 7px 8px -4px var(--jp-shadow-umbra-color),
    0 12px 17px 2px var(--jp-shadow-penumbra-color),
    0 5px 22px 4px var(--jp-shadow-ambient-color);
  --jp-elevation-z16: 0 8px 10px -5px var(--jp-shadow-umbra-color),
    0 16px 24px 2px var(--jp-shadow-penumbra-color),
    0 6px 30px 5px var(--jp-shadow-ambient-color);
  --jp-elevation-z20: 0 10px 13px -6px var(--jp-shadow-umbra-color),
    0 20px 31px 3px var(--jp-shadow-penumbra-color),
    0 8px 38px 7px var(--jp-shadow-ambient-color);
  --jp-elevation-z24: 0 11px 15px -7px var(--jp-shadow-umbra-color),
    0 24px 38px 3px var(--jp-shadow-penumbra-color),
    0 9px 46px 8px var(--jp-shadow-ambient-color);

  /* Borders
   *
   * The following variables, specify the visual styling of borders in JupyterLab.
   */

  --jp-border-width: 1px;
  --jp-border-color0: var(--md-grey-400);
  --jp-border-color1: var(--md-grey-400);
  --jp-border-color2: var(--md-grey-300);
  --jp-border-color3: var(--md-grey-200);
  --jp-inverse-border-color: var(--md-grey-600);
  --jp-border-radius: 2px;

  /* UI Fonts
   *
   * The UI font CSS variables are used for the typography all of the JupyterLab
   * user interface elements that are not directly user generated content.
   *
   * The font sizing here is done assuming that the body font size of --jp-ui-font-size1
   * is applied to a parent element. When children elements, such as headings, are sized
   * in em all things will be computed relative to that body size.
   */

  --jp-ui-font-scale-factor: 1.2;
  --jp-ui-font-size0: 0.83333em;
  --jp-ui-font-size1: 13px; /* Base font size */
  --jp-ui-font-size2: 1.2em;
  --jp-ui-font-size3: 1.44em;
  --jp-ui-font-family: system-ui, -apple-system, blinkmacsystemfont, 'Segoe UI',
    helvetica, arial, sans-serif, 'Apple Color Emoji', 'Segoe UI Emoji',
    'Segoe UI Symbol';

  /*
   * Use these font colors against the corresponding main layout colors.
   * In a light theme, these go from dark to light.
   */

  /* Defaults use Material Design specification */
  --jp-ui-font-color0: rgba(0, 0, 0, 1);
  --jp-ui-font-color1: rgba(0, 0, 0, 0.87);
  --jp-ui-font-color2: rgba(0, 0, 0, 0.54);
  --jp-ui-font-color3: rgba(0, 0, 0, 0.38);

  /*
   * Use these against the brand/accent/warn/error colors.
   * These will typically go from light to darker, in both a dark and light theme.
   */

  --jp-ui-inverse-font-color0: rgba(255, 255, 255, 1);
  --jp-ui-inverse-font-color1: rgba(255, 255, 255, 1);
  --jp-ui-inverse-font-color2: rgba(255, 255, 255, 0.7);
  --jp-ui-inverse-font-color3: rgba(255, 255, 255, 0.5);

  /* Content Fonts
   *
   * Content font variables are used for typography of user generated content.
   *
   * The font sizing here is done assuming that the body font size of --jp-content-font-size1
   * is applied to a parent element. When children elements, such as headings, are sized
   * in em all things will be computed relative to that body size.
   */

  --jp-content-line-height: 1.6;
  --jp-content-font-scale-factor: 1.2;
  --jp-content-font-size0: 0.83333em;
  --jp-content-font-size1: 14px; /* Base font size */
  --jp-content-font-size2: 1.2em;
  --jp-content-font-size3: 1.44em;
  --jp-content-font-size4: 1.728em;
  --jp-content-font-size5: 2.0736em;

  /* This gives a magnification of about 125% in presentation mode over normal. */
  --jp-content-presentation-font-size1: 17px;
  --jp-content-heading-line-height: 1;
  --jp-content-heading-margin-top: 1.2em;
  --jp-content-heading-margin-bottom: 0.8em;
  --jp-content-heading-font-weight: 500;

  /* Defaults use Material Design specification */
  --jp-content-font-color0: rgba(0, 0, 0, 1);
  --jp-content-font-color1: rgba(0, 0, 0, 0.87);
  --jp-content-font-color2: rgba(0, 0, 0, 0.54);
  --jp-content-font-color3: rgba(0, 0, 0, 0.38);
  --jp-content-link-color: var(--md-blue-900);
  --jp-content-font-family: system-ui, -apple-system, blinkmacsystemfont,
    'Segoe UI', helvetica, arial, sans-serif, 'Apple Color Emoji',
    'Segoe UI Emoji', 'Segoe UI Symbol';

  /*
   * Code Fonts
   *
   * Code font variables are used for typography of code and other monospaces content.
   */

  --jp-code-font-size: 13px;
  --jp-code-line-height: 1.3077; /* 17px for 13px base */
  --jp-code-padding: 5px; /* 5px for 13px base, codemirror highlighting needs integer px value */
  --jp-code-font-family-default: menlo, consolas, 'DejaVu Sans Mono', monospace;
  --jp-code-font-family: var(--jp-code-font-family-default);

  /* This gives a magnification of about 125% in presentation mode over normal. */
  --jp-code-presentation-font-size: 16px;

  /* may need to tweak cursor width if you change font size */
  --jp-code-cursor-width0: 1.4px;
  --jp-code-cursor-width1: 2px;
  --jp-code-cursor-width2: 4px;

  /* Layout
   *
   * The following are the main layout colors use in JupyterLab. In a light
   * theme these would go from light to dark.
   */

  --jp-layout-color0: white;
  --jp-layout-color1: white;
  --jp-layout-color2: var(--md-grey-200);
  --jp-layout-color3: var(--md-grey-400);
  --jp-layout-color4: var(--md-grey-600);

  /* Inverse Layout
   *
   * The following are the inverse layout colors use in JupyterLab. In a light
   * theme these would go from dark to light.
   */

  --jp-inverse-layout-color0: #111;
  --jp-inverse-layout-color1: var(--md-grey-900);
  --jp-inverse-layout-color2: var(--md-grey-800);
  --jp-inverse-layout-color3: var(--md-grey-700);
  --jp-inverse-layout-color4: var(--md-grey-600);

  /* Brand/accent */

  --jp-brand-color0: var(--md-blue-900);
  --jp-brand-color1: var(--md-blue-700);
  --jp-brand-color2: var(--md-blue-300);
  --jp-brand-color3: var(--md-blue-100);
  --jp-brand-color4: var(--md-blue-50);
  --jp-accent-color0: var(--md-green-900);
  --jp-accent-color1: var(--md-green-700);
  --jp-accent-color2: var(--md-green-300);
  --jp-accent-color3: var(--md-green-100);

  /* State colors (warn, error, success, info) */

  --jp-warn-color0: var(--md-orange-900);
  --jp-warn-color1: var(--md-orange-700);
  --jp-warn-color2: var(--md-orange-300);
  --jp-warn-color3: var(--md-orange-100);
  --jp-error-color0: var(--md-red-900);
  --jp-error-color1: var(--md-red-700);
  --jp-error-color2: var(--md-red-300);
  --jp-error-color3: var(--md-red-100);
  --jp-success-color0: var(--md-green-900);
  --jp-success-color1: var(--md-green-700);
  --jp-success-color2: var(--md-green-300);
  --jp-success-color3: var(--md-green-100);
  --jp-info-color0: var(--md-cyan-900);
  --jp-info-color1: var(--md-cyan-700);
  --jp-info-color2: var(--md-cyan-300);
  --jp-info-color3: var(--md-cyan-100);

  /* Cell specific styles */

  --jp-cell-padding: 5px;
  --jp-cell-collapser-width: 8px;
  --jp-cell-collapser-min-height: 20px;
  --jp-cell-collapser-not-active-hover-opacity: 0.6;
  --jp-cell-editor-background: var(--md-grey-100);
  --jp-cell-editor-border-color: var(--md-grey-300);
  --jp-cell-editor-box-shadow: inset 0 0 2px var(--md-blue-300);
  --jp-cell-editor-active-background: var(--jp-layout-color0);
  --jp-cell-editor-active-border-color: var(--jp-brand-color1);
  --jp-cell-prompt-width: 64px;
  --jp-cell-prompt-font-family: var(--jp-code-font-family-default);
  --jp-cell-prompt-letter-spacing: 0;
  --jp-cell-prompt-opacity: 1;
  --jp-cell-prompt-not-active-opacity: 0.5;
  --jp-cell-prompt-not-active-font-color: var(--md-grey-700);

  /* A custom blend of MD grey and blue 600
   * See https://meyerweb.com/eric/tools/color-blend/#546E7A:1E88E5:5:hex */
  --jp-cell-inprompt-font-color: #307fc1;

  /* A custom blend of MD grey and orange 600
   * https://meyerweb.com/eric/tools/color-blend/#546E7A:F4511E:5:hex */
  --jp-cell-outprompt-font-color: #bf5b3d;

  /* Notebook specific styles */

  --jp-notebook-padding: 10px;
  --jp-notebook-select-background: var(--jp-layout-color1);
  --jp-notebook-multiselected-color: var(--md-blue-50);

  /* The scroll padding is calculated to fill enough space at the bottom of the
  notebook to show one single-line cell (with appropriate padding) at the top
  when the notebook is scrolled all the way to the bottom. We also subtract one
  pixel so that no scrollbar appears if we have just one single-line cell in the
  notebook. This padding is to enable a 'scroll past end' feature in a notebook.
  */
  --jp-notebook-scroll-padding: calc(
    100% - var(--jp-code-font-size) * var(--jp-code-line-height) -
      var(--jp-code-padding) - var(--jp-cell-padding) - 1px
  );

  /* Rendermime styles */

  --jp-rendermime-error-background: #fdd;
  --jp-rendermime-table-row-background: var(--md-grey-100);
  --jp-rendermime-table-row-hover-background: var(--md-light-blue-50);

  /* Dialog specific styles */

  --jp-dialog-background: rgba(0, 0, 0, 0.25);

  /* Console specific styles */

  --jp-console-padding: 10px;

  /* Toolbar specific styles */

  --jp-toolbar-border-color: var(--jp-border-color1);
  --jp-toolbar-micro-height: 8px;
  --jp-toolbar-background: var(--jp-layout-color1);
  --jp-toolbar-box-shadow: 0 0 2px 0 rgba(0, 0, 0, 0.24);
  --jp-toolbar-header-margin: 4px 4px 0 4px;
  --jp-toolbar-active-background: var(--md-grey-300);

  /* Statusbar specific styles */

  --jp-statusbar-height: 24px;

  /* Input field styles */

  --jp-input-box-shadow: inset 0 0 2px var(--md-blue-300);
  --jp-input-active-background: var(--jp-layout-color1);
  --jp-input-hover-background: var(--jp-layout-color1);
  --jp-input-background: var(--md-grey-100);
  --jp-input-border-color: var(--jp-inverse-border-color);
  --jp-input-active-border-color: var(--jp-brand-color1);
  --jp-input-active-box-shadow-color: rgba(19, 124, 189, 0.3);

  /* General editor styles */

  --jp-editor-selected-background: #d9d9d9;
  --jp-editor-selected-focused-background: #d7d4f0;
  --jp-editor-cursor-color: var(--jp-ui-font-color0);

  /* Code mirror specific styles */

  --jp-mirror-editor-keyword-color: #008000;
  --jp-mirror-editor-atom-color: #88f;
  --jp-mirror-editor-number-color: #080;
  --jp-mirror-editor-def-color: #00f;
  --jp-mirror-editor-variable-color: var(--md-grey-900);
  --jp-mirror-editor-variable-2-color: rgb(0, 54, 109);
  --jp-mirror-editor-variable-3-color: #085;
  --jp-mirror-editor-punctuation-color: #05a;
  --jp-mirror-editor-property-color: #05a;
  --jp-mirror-editor-operator-color: #a2f;
  --jp-mirror-editor-comment-color: #408080;
  --jp-mirror-editor-string-color: #ba2121;
  --jp-mirror-editor-string-2-color: #708;
  --jp-mirror-editor-meta-color: #a2f;
  --jp-mirror-editor-qualifier-color: #555;
  --jp-mirror-editor-builtin-color: #008000;
  --jp-mirror-editor-bracket-color: #997;
  --jp-mirror-editor-tag-color: #170;
  --jp-mirror-editor-attribute-color: #00c;
  --jp-mirror-editor-header-color: blue;
  --jp-mirror-editor-quote-color: #090;
  --jp-mirror-editor-link-color: #00c;
  --jp-mirror-editor-error-color: #f00;
  --jp-mirror-editor-hr-color: #999;

  /*
    RTC user specific colors.
    These colors are used for the cursor, username in the editor,
    and the icon of the user.
  */

  --jp-collaborator-color1: #ffad8e;
  --jp-collaborator-color2: #dac83d;
  --jp-collaborator-color3: #72dd76;
  --jp-collaborator-color4: #00e4d0;
  --jp-collaborator-color5: #45d4ff;
  --jp-collaborator-color6: #e2b1ff;
  --jp-collaborator-color7: #ff9de6;

  /* Vega extension styles */

  --jp-vega-background: white;

  /* Sidebar-related styles */

  --jp-sidebar-min-width: 250px;

  /* Search-related styles */

  --jp-search-toggle-off-opacity: 0.5;
  --jp-search-toggle-hover-opacity: 0.8;
  --jp-search-toggle-on-opacity: 1;
  --jp-search-selected-match-background-color: rgb(245, 200, 0);
  --jp-search-selected-match-color: black;
  --jp-search-unselected-match-background-color: var(
    --jp-inverse-layout-color0
  );
  --jp-search-unselected-match-color: var(--jp-ui-inverse-font-color0);

  /* Icon colors that work well with light or dark backgrounds */
  --jp-icon-contrast-color0: var(--md-purple-600);
  --jp-icon-contrast-color1: var(--md-green-600);
  --jp-icon-contrast-color2: var(--md-pink-600);
  --jp-icon-contrast-color3: var(--md-blue-600);

  /* Button colors */
  --jp-accept-color-normal: var(--md-blue-700);
  --jp-accept-color-hover: var(--md-blue-800);
  --jp-accept-color-active: var(--md-blue-900);
  --jp-warn-color-normal: var(--md-red-700);
  --jp-warn-color-hover: var(--md-red-800);
  --jp-warn-color-active: var(--md-red-900);
  --jp-reject-color-normal: var(--md-grey-600);
  --jp-reject-color-hover: var(--md-grey-700);
  --jp-reject-color-active: var(--md-grey-800);

  /* File or activity icons and switch semantic variables */
  --jp-jupyter-icon-color: #f37626;
  --jp-notebook-icon-color: #f37626;
  --jp-json-icon-color: var(--md-orange-700);
  --jp-console-icon-background-color: var(--md-blue-700);
  --jp-console-icon-color: white;
  --jp-terminal-icon-background-color: var(--md-grey-800);
  --jp-terminal-icon-color: var(--md-grey-200);
  --jp-text-editor-icon-color: var(--md-grey-700);
  --jp-inspector-icon-color: var(--md-grey-700);
  --jp-switch-color: var(--md-grey-400);
  --jp-switch-true-position-color: var(--md-orange-900);
}
</style>
<style type="text/css">
/* Force rendering true colors when outputing to pdf */
* {
  -webkit-print-color-adjust: exact;
}

/* Misc */
a.anchor-link {
  display: none;
}

/* Input area styling */
.jp-InputArea {
  overflow: hidden;
}

.jp-InputArea-editor {
  overflow: hidden;
}

.cm-editor.cm-s-jupyter .highlight pre {
/* weird, but --jp-code-padding defined to be 5px but 4px horizontal padding is hardcoded for pre.cm-line */
  padding: var(--jp-code-padding) 4px;
  margin: 0;

  font-family: inherit;
  font-size: inherit;
  line-height: inherit;
  color: inherit;

}

.jp-OutputArea-output pre {
  line-height: inherit;
  font-family: inherit;
}

.jp-RenderedText pre {
  color: var(--jp-content-font-color1);
  font-size: var(--jp-code-font-size);
}

/* Hiding the collapser by default */
.jp-Collapser {
  display: none;
}

@page {
    margin: 0.5in; /* Margin for each printed piece of paper */
}

@media print {
  .jp-Cell-inputWrapper,
  .jp-Cell-outputWrapper {
    display: block;
  }
}
</style>
<!-- Load mathjax -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.7/latest.js?config=TeX-AMS_CHTML-full,Safe"> </script>
<!-- MathJax configuration -->
<script type="text/x-mathjax-config">
    init_mathjax = function() {
        if (window.MathJax) {
        // MathJax loaded
            MathJax.Hub.Config({
                TeX: {
                    equationNumbers: {
                    autoNumber: "AMS",
                    useLabelIds: true
                    }
                },
                tex2jax: {
                    inlineMath: [ ['$','$'], ["\\(","\\)"] ],
                    displayMath: [ ['$$','$$'], ["\\[","\\]"] ],
                    processEscapes: true,
                    processEnvironments: true
                },
                displayAlign: 'center',
                messageStyle: 'none',
                CommonHTML: {
                    linebreaks: {
                    automatic: true
                    }
                }
            });

            MathJax.Hub.Queue(["Typeset", MathJax.Hub]);
        }
    }
    init_mathjax();
    </script>
<!-- End of mathjax configuration --><script type="module">
  document.addEventListener("DOMContentLoaded", async () => {
    const diagrams = document.querySelectorAll(".jp-Mermaid > pre.mermaid");
    // do not load mermaidjs if not needed
    if (!diagrams.length) {
      return;
    }
    const mermaid = (await import("https://cdnjs.cloudflare.com/ajax/libs/mermaid/11.10.0/mermaid.esm.min.mjs")).default;
    const elkUrl = "https://cdnjs.cloudflare.com/ajax/libs/mermaid-layout-elk/0.1.9/mermaid-layout-elk.esm.min.mjs";
    if(elkUrl) {
      const elkLayouts = (await import(elkUrl)).default;
      mermaid.registerLayoutLoaders(elkLayouts);
    }
    const parser = new DOMParser();

    mermaid.initialize({
      maxTextSize: 100000,
      maxEdges: 100000,
      startOnLoad: false,
      fontFamily: window
        .getComputedStyle(document.body)
        .getPropertyValue("--jp-ui-font-family"),
      theme: document.querySelector("body[data-jp-theme-light='true']")
        ? "default"
        : "dark",
    });

    let _nextMermaidId = 0;

    function makeMermaidImage(svg) {
      const img = document.createElement("img");
      const doc = parser.parseFromString(svg, "image/svg+xml");
      const svgEl = doc.querySelector("svg");
      const { maxWidth } = svgEl?.style || {};
      const firstTitle = doc.querySelector("title");
      const firstDesc = doc.querySelector("desc");

      img.setAttribute("src", `data:image/svg+xml,${encodeURIComponent(svg)}`);
      if (maxWidth) {
        img.width = parseInt(maxWidth);
      }
      if (firstTitle) {
        img.setAttribute("alt", firstTitle.textContent);
      }
      if (firstDesc) {
        const caption = document.createElement("figcaption");
        caption.className = "sr-only";
        caption.textContent = firstDesc.textContent;
        return [img, caption];
      }
      return [img];
    }

    async function makeMermaidError(text) {
      let errorMessage = "";
      try {
        await mermaid.parse(text);
      } catch (err) {
        errorMessage = `${err}`;
      }

      const result = document.createElement("details");
      result.className = 'jp-RenderedMermaid-Details';
      const summary = document.createElement("summary");
      summary.className = 'jp-RenderedMermaid-Summary';
      const pre = document.createElement("pre");
      const code = document.createElement("code");
      code.innerText = text;
      pre.appendChild(code);
      summary.appendChild(pre);
      result.appendChild(summary);

      const warning = document.createElement("pre");
      warning.innerText = errorMessage;
      result.appendChild(warning);
      return [result];
    }

    async function renderOneMarmaid(src) {
      const id = `jp-mermaid-${_nextMermaidId++}`;
      const parent = src.parentNode;
      let raw = src.textContent.trim();
      const el = document.createElement("div");
      el.style.visibility = "hidden";
      document.body.appendChild(el);
      let results = null;
      let output = null;
      try {
        let { svg } = await mermaid.render(id, raw, el);
        svg = cleanMermaidSvg(svg);
        results = makeMermaidImage(svg);
        output = document.createElement("figure");
        results.map(output.appendChild, output);
      } catch (err) {
        parent.classList.add("jp-mod-warning");
        results = await makeMermaidError(raw);
        output = results[0];
      } finally {
        el.remove();
      }
      parent.classList.add("jp-RenderedMermaid");
      parent.appendChild(output);
    }


    /**
     * Post-process to ensure mermaid diagrams contain only valid SVG and XHTML.
     */
    function cleanMermaidSvg(svg) {
      svg = svg.replace(RE_VOID_ELEMENT, replaceVoidElement);
      return `${SVG_XML_HEADER}${svg}`;
    }


    /**
     * A regular expression for all void elements, which may include attributes and
     * a slash.
     *
     * @see https://developer.mozilla.org/en-US/docs/Glossary/Void_element
     *
     * Of these, only `<br>` is generated by Mermaid in place of `\n`,
     * but _any_ "malformed" tag will break the SVG rendering entirely.
     */
    const RE_VOID_ELEMENT =
      /<\s*(area|base|br|col|embed|hr|img|input|link|meta|param|source|track|wbr)\s*([^>]*?)\s*>/gi;

    /**
     * Ensure a void element is closed with a slash, preserving any attributes.
     */
    function replaceVoidElement(match, tag, rest) {
      rest = rest.trim();
      if (!rest.endsWith('/')) {
        rest = `${rest} /`;
      }
      return `<${tag} ${rest}>`;
    }


  /**
   * Named HTML entities with their decimal equivalent codes.
   *
   * @see https://www.w3.org/TR/WD-html40-970708/sgml/entities.html
   * */
  const HTML_ENTITIES = `<!ENTITY Aacute "&#193;">
<!ENTITY aacute "&#225;">
<!ENTITY Acirc "&#194;">
<!ENTITY acirc "&#226;">
<!ENTITY acute "&#180;">
<!ENTITY AElig "&#198;">
<!ENTITY aelig "&#230;">
<!ENTITY Agrave "&#192;">
<!ENTITY agrave "&#224;">
<!ENTITY alefsym "&#8501;">
<!ENTITY Alpha "&#913;">
<!ENTITY alpha "&#945;">
<!ENTITY amp "&#38;">
<!ENTITY and "&#8869;">
<!ENTITY ang "&#8736;">
<!ENTITY Aring "&#197;">
<!ENTITY aring "&#229;">
<!ENTITY asymp "&#8776;">
<!ENTITY Atilde "&#195;">
<!ENTITY atilde "&#227;">
<!ENTITY Auml "&#196;">
<!ENTITY auml "&#228;">
<!ENTITY bdquo "&#8222;">
<!ENTITY Beta "&#914;">
<!ENTITY beta "&#946;">
<!ENTITY brvbar "&#166;">
<!ENTITY bull "&#8226;">
<!ENTITY cap "&#8745;">
<!ENTITY Ccedil "&#199;">
<!ENTITY ccedil "&#231;">
<!ENTITY cedil "&#184;">
<!ENTITY cent "&#162;">
<!ENTITY Chi "&#935;">
<!ENTITY chi "&#967;">
<!ENTITY circ "&#710;">
<!ENTITY clubs "&#9827;">
<!ENTITY cong "&#8773;">
<!ENTITY copy "&#169;">
<!ENTITY crarr "&#8629;">
<!ENTITY cup "&#8746;">
<!ENTITY curren "&#164;">
<!ENTITY dagger "&#8224;">
<!ENTITY Dagger "&#8225;">
<!ENTITY darr "&#8595;">
<!ENTITY dArr "&#8659;">
<!ENTITY deg "&#176;">
<!ENTITY Delta "&#916;">
<!ENTITY delta "&#948;">
<!ENTITY diams "&#9830;">
<!ENTITY divide "&#247;">
<!ENTITY Eacute "&#201;">
<!ENTITY eacute "&#233;">
<!ENTITY Ecirc "&#202;">
<!ENTITY ecirc "&#234;">
<!ENTITY Egrave "&#200;">
<!ENTITY egrave "&#232;">
<!ENTITY empty "&#8709;">
<!ENTITY emsp "&#8195;">
<!ENTITY ensp "&#8194;">
<!ENTITY epsilon "&#949;">
<!ENTITY Epsilon "&#917;">
<!ENTITY equiv "&#8801;">
<!ENTITY Eta "&#919;">
<!ENTITY eta "&#951;">
<!ENTITY ETH "&#208;">
<!ENTITY eth "&#240;">
<!ENTITY Euml "&#203;">
<!ENTITY euml "&#235;">
<!ENTITY exist "&#8707;">
<!ENTITY fnof "&#402;">
<!ENTITY forall "&#8704;">
<!ENTITY frac12 "&#189;">
<!ENTITY frac14 "&#188;">
<!ENTITY frac34 "&#190;">
<!ENTITY frasl "&#8260;">
<!ENTITY Gamma "&#915;">
<!ENTITY gamma "&#947;">
<!ENTITY ge "&#8805;">
<!ENTITY gt "&#62;">
<!ENTITY harr "&#8596;">
<!ENTITY hArr "&#8660;">
<!ENTITY hearts "&#9829;">
<!ENTITY hellip "&#8230;">
<!ENTITY Iacute "&#205;">
<!ENTITY iacute "&#237;">
<!ENTITY Icirc "&#206;">
<!ENTITY icirc "&#238;">
<!ENTITY iexcl "&#161;">
<!ENTITY Igrave "&#204;">
<!ENTITY igrave "&#236;">
<!ENTITY image "&#8465;">
<!ENTITY infin "&#8734;">
<!ENTITY int "&#8747;">
<!ENTITY Iota "&#921;">
<!ENTITY iota "&#953;">
<!ENTITY iquest "&#191;">
<!ENTITY isin "&#8712;">
<!ENTITY Iuml "&#207;">
<!ENTITY iuml "&#239;">
<!ENTITY Kappa "&#922;">
<!ENTITY kappa "&#954;">
<!ENTITY Lambda "&#923;">
<!ENTITY lambda "&#955;">
<!ENTITY lang "&#9001;">
<!ENTITY laquo "&#171;">
<!ENTITY larr "&#8592;">
<!ENTITY lArr "&#8656;">
<!ENTITY lceil "&#8968;">
<!ENTITY ldquo "&#8220;">
<!ENTITY le "&#8804;">
<!ENTITY lfloor "&#8970;">
<!ENTITY lowast "&#8727;">
<!ENTITY loz "&#9674;">
<!ENTITY lrm "&#8206;">
<!ENTITY lsaquo "&#8249;">
<!ENTITY lsquo "&#8216;">
<!ENTITY lt "&#60;">
<!ENTITY macr "&#175;">
<!ENTITY mdash "&#8212;">
<!ENTITY micro "&#181;">
<!ENTITY middot "&#183;">
<!ENTITY minus "&#8722;">
<!ENTITY Mu "&#924;">
<!ENTITY mu "&#956;">
<!ENTITY nabla "&#8711;">
<!ENTITY nbsp "&#160;">
<!ENTITY ndash "&#8211;">
<!ENTITY ne "&#8800;">
<!ENTITY ni "&#8715;">
<!ENTITY not "&#172;">
<!ENTITY notin "&#8713;">
<!ENTITY nsub "&#8836;">
<!ENTITY Ntilde "&#209;">
<!ENTITY ntilde "&#241;">
<!ENTITY Nu "&#925;">
<!ENTITY nu "&#957;">
<!ENTITY Oacute "&#211;">
<!ENTITY oacute "&#243;">
<!ENTITY Ocirc "&#212;">
<!ENTITY ocirc "&#244;">
<!ENTITY OElig "&#338;">
<!ENTITY oelig "&#339;">
<!ENTITY Ograve "&#210;">
<!ENTITY ograve "&#242;">
<!ENTITY oline "&#8254;">
<!ENTITY Omega "&#937;">
<!ENTITY omega "&#969;">
<!ENTITY Omicron "&#927;">
<!ENTITY omicron "&#959;">
<!ENTITY oplus "&#8853;">
<!ENTITY or "&#8870;">
<!ENTITY ordf "&#170;">
<!ENTITY ordm "&#186;">
<!ENTITY Oslash "&#216;">
<!ENTITY oslash "&#248;">
<!ENTITY Otilde "&#213;">
<!ENTITY otilde "&#245;">
<!ENTITY otimes "&#8855;">
<!ENTITY Ouml "&#214;">
<!ENTITY ouml "&#246;">
<!ENTITY para "&#182;">
<!ENTITY part "&#8706;">
<!ENTITY permil "&#8240;">
<!ENTITY perp "&#8869;">
<!ENTITY Phi "&#934;">
<!ENTITY phi "&#966;">
<!ENTITY Pi "&#928;">
<!ENTITY pi "&#960;">
<!ENTITY piv "&#982;">
<!ENTITY plusmn "&#177;">
<!ENTITY pound "&#163;">
<!ENTITY prime "&#8242;">
<!ENTITY Prime "&#8243;">
<!ENTITY prod "&#8719;">
<!ENTITY prop "&#8733;">
<!ENTITY Psi "&#936;">
<!ENTITY psi "&#968;">
<!ENTITY quot "&#34;">
<!ENTITY radic "&#8730;">
<!ENTITY rang "&#9002;">
<!ENTITY raquo "&#187;">
<!ENTITY rarr "&#8594;">
<!ENTITY rArr "&#8658;">
<!ENTITY rceil "&#8969;">
<!ENTITY rdquo "&#8221;">
<!ENTITY real "&#8476;">
<!ENTITY reg "&#174;">
<!ENTITY rfloor "&#8971;">
<!ENTITY Rho "&#929;">
<!ENTITY rho "&#961;">
<!ENTITY rlm "&#8207;">
<!ENTITY rsaquo "&#8250;">
<!ENTITY rsquo "&#8217;">
<!ENTITY sbquo "&#8218;">
<!ENTITY Scaron "&#352;">
<!ENTITY scaron "&#353;">
<!ENTITY sdot "&#8901;">
<!ENTITY sect "&#167;">
<!ENTITY shy "&#173;">
<!ENTITY Sigma "&#931;">
<!ENTITY sigma "&#963;">
<!ENTITY sigmaf "&#962;">
<!ENTITY sim "&#8764;">
<!ENTITY spades "&#9824;">
<!ENTITY sub "&#8834;">
<!ENTITY sube "&#8838;">
<!ENTITY sum "&#8721;">
<!ENTITY sup "&#8835;">
<!ENTITY sup1 "&#185;">
<!ENTITY sup2 "&#178;">
<!ENTITY sup3 "&#179;">
<!ENTITY supe "&#8839;">
<!ENTITY szlig "&#223;">
<!ENTITY Tau "&#932;">
<!ENTITY tau "&#964;">
<!ENTITY there4 "&#8756;">
<!ENTITY Theta "&#920;">
<!ENTITY theta "&#952;">
<!ENTITY thetasym "&#977;">
<!ENTITY thinsp "&#8201;">
<!ENTITY THORN "&#222;">
<!ENTITY thorn "&#254;">
<!ENTITY tilde "&#732;">
<!ENTITY times "&#215;">
<!ENTITY trade "&#8482;">
<!ENTITY Uacute "&#218;">
<!ENTITY uacute "&#250;">
<!ENTITY uarr "&#8593;">
<!ENTITY uArr "&#8657;">
<!ENTITY Ucirc "&#219;">
<!ENTITY ucirc "&#251;">
<!ENTITY Ugrave "&#217;">
<!ENTITY ugrave "&#249;">
<!ENTITY uml "&#168;">
<!ENTITY upsih "&#978;">
<!ENTITY Upsilon "&#933;">
<!ENTITY upsilon "&#965;">
<!ENTITY Uuml "&#220;">
<!ENTITY uuml "&#252;">
<!ENTITY weierp "&#8472;">
<!ENTITY Xi "&#926;">
<!ENTITY xi "&#958;">
<!ENTITY Yacute "&#221;">
<!ENTITY yacute "&#253;">
<!ENTITY yen "&#165;">
<!ENTITY Yuml "&#376;">
<!ENTITY yuml "&#255;">
<!ENTITY Zeta "&#918;">
<!ENTITY zeta "&#950;">
<!ENTITY zwj "&#8205;">
<!ENTITY zwnj "&#8204;">`.replace(/\n/g, ' ');

  /**
   * A reasonably strict xml declaration.
   */
  const XML_DECL = '<?xml version="1.0" standalone="no"?>';

  /**
   * The beginning of the XML doctype declaration.
   */
  const DOCTYPE_START = `<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd" [`;

  /**
   * The end of the XML docype declaration.
   */
  const DOCTYPE_END = ']>';

  /**
   * A full header for an SVG XML document.
   */
  const SVG_XML_HEADER = `${XML_DECL}
    ${DOCTYPE_START}${HTML_ENTITIES}${DOCTYPE_END}`;

    void Promise.all([...diagrams].map(renderOneMarmaid));
  });
</script>
<style>
  .jp-Mermaid:not(.jp-RenderedMermaid) {
    display: none;
  }

  .jp-RenderedMermaid {
    overflow: auto;
    display: flex;
  }

  .jp-RenderedMermaid.jp-mod-warning {
    width: auto;
    padding: 0.5em;
    margin-top: 0.5em;
    border: var(--jp-border-width) solid var(--jp-warn-color2);
    border-radius: var(--jp-border-radius);
    color: var(--jp-ui-font-color1);
    font-size: var(--jp-ui-font-size1);
    white-space: pre-wrap;
    word-wrap: break-word;
  }

  .jp-RenderedMermaid figure {
    margin: 0;
    overflow: auto;
    max-width: 100%;
  }

  .jp-RenderedMermaid img {
    max-width: 100%;
  }

  .jp-RenderedMermaid-Details > pre {
    margin-top: 1em;
  }

  .jp-RenderedMermaid-Summary {
    color: var(--jp-warn-color2);
  }

  .jp-RenderedMermaid:not(.jp-mod-warning) pre {
    display: none;
  }

  .jp-RenderedMermaid-Summary > pre {
    display: inline-block;
    white-space: normal;
  }
</style>
<!-- End of mermaid configuration --></head>
<body class="jp-Notebook" data-jp-theme-light="true" data-jp-theme-name="JupyterLab Light">
<main>
<div class="jp-Cell jp-MarkdownCell jp-Notebook-cell" id="cell-id=4f2ddb73">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea"><div class="jp-InputPrompt jp-InputArea-prompt">
</div><div class="jp-RenderedHTMLCommon jp-RenderedMarkdown jp-MarkdownOutput" data-mime-type="text/markdown">
<h1 id="%F0%9F%93%8A-Task-1-:-Sales-Data-Analysis">📊 Task-1 : Sales Data Analysis<a class="anchor-link" href="#%F0%9F%93%8A-Task-1-:-Sales-Data-Analysis">¶</a></h1><table>
<thead>
<tr>
<th></th>
<th></th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Intern Name</strong></td>
<td>Gokula Lakshmi</td>
</tr>
<tr>
<td><strong>College</strong></td>
<td>Ramco Institute of Technology</td>
</tr>
<tr>
<td><strong>Internship</strong></td>
<td>Infobyte Technology — Data Analyst Domain</td>
</tr>
<tr>
<td><strong>Date</strong></td>
<td>May 2026</td>
</tr>
</tbody>
</table>
<hr/>
<h3 id="%F0%9F%8E%AF-Objective">🎯 Objective<a class="anchor-link" href="#%F0%9F%8E%AF-Objective">¶</a></h3><p>Analyze sales data to identify <strong>trends</strong>, <strong>seasonal effects</strong>, and <strong>performance of different products</strong> across regions, categories and customer segments.</p>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=5ee74c78">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [1]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Step 1 - Importing all required libraries</span>
<span class="c1"># pandas  - to work with data</span>
<span class="c1"># matplotlib &amp; seaborn - to make charts</span>
<span class="c1"># numpy - for number calculations</span>

<span class="kn">import</span><span class="w"> </span><span class="nn">pandas</span><span class="w"> </span><span class="k">as</span><span class="w"> </span><span class="nn">pd</span>
<span class="kn">import</span><span class="w"> </span><span class="nn">numpy</span><span class="w"> </span><span class="k">as</span><span class="w"> </span><span class="nn">np</span>
<span class="kn">import</span><span class="w"> </span><span class="nn">matplotlib.pyplot</span><span class="w"> </span><span class="k">as</span><span class="w"> </span><span class="nn">plt</span>
<span class="kn">import</span><span class="w"> </span><span class="nn">matplotlib.ticker</span><span class="w"> </span><span class="k">as</span><span class="w"> </span><span class="nn">mticker</span>
<span class="kn">import</span><span class="w"> </span><span class="nn">seaborn</span><span class="w"> </span><span class="k">as</span><span class="w"> </span><span class="nn">sns</span>
<span class="kn">import</span><span class="w"> </span><span class="nn">warnings</span>
<span class="kn">from</span><span class="w"> </span><span class="nn">datetime</span><span class="w"> </span><span class="kn">import</span> <span class="n">datetime</span><span class="p">,</span> <span class="n">timedelta</span>
<span class="n">warnings</span><span class="o">.</span><span class="n">filterwarnings</span><span class="p">(</span><span class="s1">'ignore'</span><span class="p">)</span>

<span class="nb">print</span><span class="p">(</span><span class="s2">"✅ All libraries loaded successfully!"</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>✅ All libraries loaded successfully!
</pre>
</div>
</div>
</div>
</div>
</div>
<div class="jp-Cell jp-MarkdownCell jp-Notebook-cell" id="cell-id=32a98120">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea"><div class="jp-InputPrompt jp-InputArea-prompt">
</div><div class="jp-RenderedHTMLCommon jp-RenderedMarkdown jp-MarkdownOutput" data-mime-type="text/markdown">
<h2 id="%F0%9F%93%A6-Step-2-%E2%80%94-Loading-the-Dataset">📦 Step 2 — Loading the Dataset<a class="anchor-link" href="#%F0%9F%93%A6-Step-2-%E2%80%94-Loading-the-Dataset">¶</a></h2><p>I created a Superstore Sales dataset with <strong>2000 rows</strong> covering <strong>2021 to 2023</strong>.</p>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=83410c71">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [2]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Creating the Superstore Sales Dataset</span>
<span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">seed</span><span class="p">(</span><span class="mi">42</span><span class="p">)</span>

<span class="n">categories</span>     <span class="o">=</span> <span class="p">[</span><span class="s1">'Furniture'</span><span class="p">,</span> <span class="s1">'Office Supplies'</span><span class="p">,</span> <span class="s1">'Technology'</span><span class="p">]</span>
<span class="n">sub_categories</span> <span class="o">=</span> <span class="p">{</span>
    <span class="s1">'Furniture'</span>       <span class="p">:</span> <span class="p">[</span><span class="s1">'Chairs'</span><span class="p">,</span> <span class="s1">'Tables'</span><span class="p">,</span> <span class="s1">'Bookcases'</span><span class="p">,</span> <span class="s1">'Furnishings'</span><span class="p">],</span>
    <span class="s1">'Office Supplies'</span> <span class="p">:</span> <span class="p">[</span><span class="s1">'Binders'</span><span class="p">,</span> <span class="s1">'Paper'</span><span class="p">,</span> <span class="s1">'Storage'</span><span class="p">,</span> <span class="s1">'Art'</span><span class="p">,</span> <span class="s1">'Envelopes'</span><span class="p">],</span>
    <span class="s1">'Technology'</span>      <span class="p">:</span> <span class="p">[</span><span class="s1">'Phones'</span><span class="p">,</span> <span class="s1">'Accessories'</span><span class="p">,</span> <span class="s1">'Machines'</span><span class="p">,</span> <span class="s1">'Copiers'</span><span class="p">],</span>
<span class="p">}</span>
<span class="n">regions</span>   <span class="o">=</span> <span class="p">[</span><span class="s1">'East'</span><span class="p">,</span> <span class="s1">'West'</span><span class="p">,</span> <span class="s1">'Central'</span><span class="p">,</span> <span class="s1">'South'</span><span class="p">]</span>
<span class="n">segments</span>  <span class="o">=</span> <span class="p">[</span><span class="s1">'Consumer'</span><span class="p">,</span> <span class="s1">'Corporate'</span><span class="p">,</span> <span class="s1">'Home Office'</span><span class="p">]</span>
<span class="n">ship_mode</span> <span class="o">=</span> <span class="p">[</span><span class="s1">'Standard Class'</span><span class="p">,</span> <span class="s1">'Second Class'</span><span class="p">,</span> <span class="s1">'First Class'</span><span class="p">,</span> <span class="s1">'Same Day'</span><span class="p">]</span>

<span class="n">total_rows</span> <span class="o">=</span> <span class="mi">2000</span>
<span class="n">start_date</span> <span class="o">=</span> <span class="n">datetime</span><span class="p">(</span><span class="mi">2021</span><span class="p">,</span> <span class="mi">1</span><span class="p">,</span> <span class="mi">1</span><span class="p">)</span>
<span class="n">dates</span>      <span class="o">=</span> <span class="p">[</span><span class="n">start_date</span> <span class="o">+</span> <span class="n">timedelta</span><span class="p">(</span><span class="n">days</span><span class="o">=</span><span class="nb">int</span><span class="p">(</span><span class="n">x</span><span class="p">))</span>
              <span class="k">for</span> <span class="n">x</span> <span class="ow">in</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">randint</span><span class="p">(</span><span class="mi">0</span><span class="p">,</span> <span class="mi">365</span> <span class="o">*</span> <span class="mi">3</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">)]</span>

<span class="n">cat_col</span>     <span class="o">=</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">(</span><span class="n">categories</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">)</span>
<span class="n">sub_cat_col</span> <span class="o">=</span> <span class="p">[</span><span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">(</span><span class="n">sub_categories</span><span class="p">[</span><span class="n">c</span><span class="p">])</span> <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">cat_col</span><span class="p">]</span>

<span class="n">base_prices</span> <span class="o">=</span> <span class="p">{</span><span class="s1">'Furniture'</span><span class="p">:</span> <span class="mi">400</span><span class="p">,</span> <span class="s1">'Office Supplies'</span><span class="p">:</span> <span class="mi">50</span><span class="p">,</span> <span class="s1">'Technology'</span><span class="p">:</span> <span class="mi">600</span><span class="p">}</span>
<span class="n">base</span>        <span class="o">=</span> <span class="n">np</span><span class="o">.</span><span class="n">array</span><span class="p">([</span><span class="n">base_prices</span><span class="p">[</span><span class="n">c</span><span class="p">]</span> <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">cat_col</span><span class="p">])</span>
<span class="n">sales</span>       <span class="o">=</span> <span class="n">np</span><span class="o">.</span><span class="n">abs</span><span class="p">(</span><span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">normal</span><span class="p">(</span><span class="n">base</span><span class="p">,</span> <span class="n">base</span> <span class="o">*</span> <span class="mf">0.4</span><span class="p">))</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>
<span class="n">discount</span>    <span class="o">=</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">([</span><span class="mi">0</span><span class="p">,</span><span class="mf">0.1</span><span class="p">,</span><span class="mf">0.2</span><span class="p">,</span><span class="mf">0.3</span><span class="p">,</span><span class="mf">0.4</span><span class="p">,</span><span class="mf">0.5</span><span class="p">],</span> <span class="n">total_rows</span><span class="p">,</span>
                                <span class="n">p</span><span class="o">=</span><span class="p">[</span><span class="mf">0.5</span><span class="p">,</span><span class="mf">0.2</span><span class="p">,</span><span class="mf">0.15</span><span class="p">,</span><span class="mf">0.08</span><span class="p">,</span><span class="mf">0.04</span><span class="p">,</span><span class="mf">0.03</span><span class="p">])</span>
<span class="n">profit</span>      <span class="o">=</span> <span class="p">(</span><span class="n">sales</span> <span class="o">*</span> <span class="p">(</span><span class="mf">0.15</span> <span class="o">+</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">normal</span><span class="p">(</span><span class="mi">0</span><span class="p">,</span> <span class="mf">0.1</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">))</span>
               <span class="o">-</span> <span class="n">sales</span> <span class="o">*</span> <span class="n">discount</span><span class="p">)</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>
<span class="n">quantity</span>    <span class="o">=</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">randint</span><span class="p">(</span><span class="mi">1</span><span class="p">,</span> <span class="mi">10</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">)</span>

<span class="n">df</span> <span class="o">=</span> <span class="n">pd</span><span class="o">.</span><span class="n">DataFrame</span><span class="p">({</span>
    <span class="s1">'Order Date'</span>   <span class="p">:</span> <span class="n">dates</span><span class="p">,</span>
    <span class="s1">'Region'</span>       <span class="p">:</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">(</span><span class="n">regions</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">),</span>
    <span class="s1">'Segment'</span>      <span class="p">:</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">(</span><span class="n">segments</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">),</span>
    <span class="s1">'Ship Mode'</span>    <span class="p">:</span> <span class="n">np</span><span class="o">.</span><span class="n">random</span><span class="o">.</span><span class="n">choice</span><span class="p">(</span><span class="n">ship_mode</span><span class="p">,</span> <span class="n">total_rows</span><span class="p">),</span>
    <span class="s1">'Category'</span>     <span class="p">:</span> <span class="n">cat_col</span><span class="p">,</span>
    <span class="s1">'Sub-Category'</span> <span class="p">:</span> <span class="n">sub_cat_col</span><span class="p">,</span>
    <span class="s1">'Sales'</span>        <span class="p">:</span> <span class="n">sales</span><span class="p">,</span>
    <span class="s1">'Quantity'</span>     <span class="p">:</span> <span class="n">quantity</span><span class="p">,</span>
    <span class="s1">'Discount'</span>     <span class="p">:</span> <span class="n">discount</span><span class="p">,</span>
    <span class="s1">'Profit'</span>       <span class="p">:</span> <span class="n">profit</span><span class="p">,</span>
<span class="p">})</span>

<span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">]</span>    <span class="o">=</span> <span class="n">pd</span><span class="o">.</span><span class="n">to_datetime</span><span class="p">(</span><span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">])</span>
<span class="n">df</span><span class="p">[</span><span class="s1">'Year'</span><span class="p">]</span>          <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">]</span><span class="o">.</span><span class="n">dt</span><span class="o">.</span><span class="n">year</span>
<span class="n">df</span><span class="p">[</span><span class="s1">'Month'</span><span class="p">]</span>         <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">]</span><span class="o">.</span><span class="n">dt</span><span class="o">.</span><span class="n">month</span>
<span class="n">df</span><span class="p">[</span><span class="s1">'Month Name'</span><span class="p">]</span>    <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">]</span><span class="o">.</span><span class="n">dt</span><span class="o">.</span><span class="n">strftime</span><span class="p">(</span><span class="s1">'%b'</span><span class="p">)</span>
<span class="n">df</span><span class="p">[</span><span class="s1">'Quarter'</span><span class="p">]</span>       <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Order Date'</span><span class="p">]</span><span class="o">.</span><span class="n">dt</span><span class="o">.</span><span class="n">to_period</span><span class="p">(</span><span class="s1">'Q'</span><span class="p">)</span><span class="o">.</span><span class="n">astype</span><span class="p">(</span><span class="nb">str</span><span class="p">)</span>
<span class="n">df</span><span class="p">[</span><span class="s1">'Profit Margin %'</span><span class="p">]</span> <span class="o">=</span> <span class="p">(</span><span class="n">df</span><span class="p">[</span><span class="s1">'Profit'</span><span class="p">]</span> <span class="o">/</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Sales'</span><span class="p">]</span> <span class="o">*</span> <span class="mi">100</span><span class="p">)</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>

<span class="n">df</span><span class="o">.</span><span class="n">to_csv</span><span class="p">(</span><span class="s1">'superstore_sales.csv'</span><span class="p">,</span> <span class="n">index</span><span class="o">=</span><span class="kc">False</span><span class="p">)</span>

<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"✅ Dataset created!"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"   Rows    : </span><span class="si">{</span><span class="n">df</span><span class="o">.</span><span class="n">shape</span><span class="p">[</span><span class="mi">0</span><span class="p">]</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"   Columns : </span><span class="si">{</span><span class="n">df</span><span class="o">.</span><span class="n">shape</span><span class="p">[</span><span class="mi">1</span><span class="p">]</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"   Years   : </span><span class="si">{</span><span class="n">df</span><span class="p">[</span><span class="s1">'Year'</span><span class="p">]</span><span class="o">.</span><span class="n">min</span><span class="p">()</span><span class="si">}</span><span class="s2"> to </span><span class="si">{</span><span class="n">df</span><span class="p">[</span><span class="s1">'Year'</span><span class="p">]</span><span class="o">.</span><span class="n">max</span><span class="p">()</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>✅ Dataset created!
   Rows    : 2000
   Columns : 15
   Years   : 2021 to 2023
</pre>
</div>
</div>
</div>
</div>
</div>
<div class="jp-Cell jp-MarkdownCell jp-Notebook-cell" id="cell-id=1abffff9">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea"><div class="jp-InputPrompt jp-InputArea-prompt">
</div><div class="jp-RenderedHTMLCommon jp-RenderedMarkdown jp-MarkdownOutput" data-mime-type="text/markdown">
<h2 id="%F0%9F%94%8D-Step-3-%E2%80%94-Exploratory-Data-Analysis-(EDA)">🔍 Step 3 — Exploratory Data Analysis (EDA)<a class="anchor-link" href="#%F0%9F%94%8D-Step-3-%E2%80%94-Exploratory-Data-Analysis-(EDA)">¶</a></h2>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=14350998">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [3]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># First look at the data - checking first 5 rows</span>
<span class="n">df</span><span class="p">[[</span><span class="s1">'Order Date'</span><span class="p">,</span><span class="s1">'Category'</span><span class="p">,</span><span class="s1">'Region'</span><span class="p">,</span><span class="s1">'Sales'</span><span class="p">,</span><span class="s1">'Profit'</span><span class="p">,</span><span class="s1">'Discount'</span><span class="p">]]</span><span class="o">.</span><span class="n">head</span><span class="p">()</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child jp-OutputArea-executeResult">
<div class="jp-OutputPrompt jp-OutputArea-prompt">Out[3]:</div>
<div class="jp-RenderedHTMLCommon jp-RenderedHTML jp-OutputArea-output jp-OutputArea-executeResult" data-mime-type="text/html" tabindex="0">
<div>
<style scoped="">
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
<thead>
<tr style="text-align: right;">
<th></th>
<th>Order Date</th>
<th>Category</th>
<th>Region</th>
<th>Sales</th>
<th>Profit</th>
<th>Discount</th>
</tr>
</thead>
<tbody>
<tr>
<th>0</th>
<td>2023-05-11</td>
<td>Furniture</td>
<td>West</td>
<td>422.10</td>
<td>-71.23</td>
<td>0.3</td>
</tr>
<tr>
<th>1</th>
<td>2023-11-11</td>
<td>Office Supplies</td>
<td>Central</td>
<td>39.45</td>
<td>-1.69</td>
<td>0.1</td>
</tr>
<tr>
<th>2</th>
<td>2021-05-02</td>
<td>Technology</td>
<td>Central</td>
<td>696.97</td>
<td>-2.79</td>
<td>0.1</td>
</tr>
<tr>
<th>3</th>
<td>2022-04-12</td>
<td>Furniture</td>
<td>Central</td>
<td>184.58</td>
<td>33.45</td>
<td>0.0</td>
</tr>
<tr>
<th>4</th>
<td>2021-11-27</td>
<td>Furniture</td>
<td>South</td>
<td>347.77</td>
<td>36.53</td>
<td>0.0</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=4908515c">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [4]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Checking for missing values</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"Shape of dataset :"</span><span class="p">,</span> <span class="n">df</span><span class="o">.</span><span class="n">shape</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"Missing values   :"</span><span class="p">,</span> <span class="n">df</span><span class="o">.</span><span class="n">isnull</span><span class="p">()</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">sum</span><span class="p">())</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"</span><span class="se">\n</span><span class="s2">Data Types:"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="n">df</span><span class="o">.</span><span class="n">dtypes</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>Shape of dataset : (2000, 15)
Missing values   : 0

Data Types:
Order Date         datetime64[us]
Region                        str
Segment                       str
Ship Mode                     str
Category                      str
Sub-Category                  str
Sales                     float64
Quantity                    int64
Discount                  float64
Profit                    float64
Year                        int32
Month                       int32
Month Name                    str
Quarter                       str
Profit Margin %           float64
dtype: object
</pre>
</div>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=0fe14c93">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [5]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Basic statistics of the dataset</span>
<span class="n">df</span><span class="p">[[</span><span class="s1">'Sales'</span><span class="p">,</span><span class="s1">'Quantity'</span><span class="p">,</span><span class="s1">'Discount'</span><span class="p">,</span><span class="s1">'Profit'</span><span class="p">]]</span><span class="o">.</span><span class="n">describe</span><span class="p">()</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child jp-OutputArea-executeResult">
<div class="jp-OutputPrompt jp-OutputArea-prompt">Out[5]:</div>
<div class="jp-RenderedHTMLCommon jp-RenderedHTML jp-OutputArea-output jp-OutputArea-executeResult" data-mime-type="text/html" tabindex="0">
<div>
<style scoped="">
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
<thead>
<tr style="text-align: right;">
<th></th>
<th>Sales</th>
<th>Quantity</th>
<th>Discount</th>
<th>Profit</th>
</tr>
</thead>
<tbody>
<tr>
<th>count</th>
<td>2000.00</td>
<td>2000.00</td>
<td>2000.00</td>
<td>2000.00</td>
</tr>
<tr>
<th>mean</th>
<td>355.77</td>
<td>4.93</td>
<td>0.11</td>
<td>15.07</td>
</tr>
<tr>
<th>std</th>
<td>279.43</td>
<td>2.57</td>
<td>0.13</td>
<td>75.55</td>
</tr>
<tr>
<th>min</th>
<td>1.13</td>
<td>1.00</td>
<td>0.00</td>
<td>-428.90</td>
</tr>
<tr>
<th>25%</th>
<td>64.35</td>
<td>3.00</td>
<td>0.00</td>
<td>-7.32</td>
</tr>
<tr>
<th>50%</th>
<td>354.11</td>
<td>5.00</td>
<td>0.10</td>
<td>6.89</td>
</tr>
<tr>
<th>75%</th>
<td>551.14</td>
<td>7.00</td>
<td>0.20</td>
<td>47.06</td>
</tr>
<tr>
<th>max</th>
<td>1281.81</td>
<td>9.00</td>
<td>0.50</td>
<td>495.50</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=7dac355d">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [6]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Sales and Profit by Category</span>
<span class="n">cat_summary</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Category'</span><span class="p">)[[</span><span class="s1">'Sales'</span><span class="p">,</span><span class="s1">'Profit'</span><span class="p">]]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>
<span class="n">cat_summary</span><span class="p">[</span><span class="s1">'Profit Margin %'</span><span class="p">]</span> <span class="o">=</span> <span class="p">(</span><span class="n">cat_summary</span><span class="p">[</span><span class="s1">'Profit'</span><span class="p">]</span> <span class="o">/</span> <span class="n">cat_summary</span><span class="p">[</span><span class="s1">'Sales'</span><span class="p">]</span> <span class="o">*</span> <span class="mi">100</span><span class="p">)</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span>
<span class="n">cat_summary</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child jp-OutputArea-executeResult">
<div class="jp-OutputPrompt jp-OutputArea-prompt">Out[6]:</div>
<div class="jp-RenderedHTMLCommon jp-RenderedHTML jp-OutputArea-output jp-OutputArea-executeResult" data-mime-type="text/html" tabindex="0">
<div>
<style scoped="">
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
<thead>
<tr style="text-align: right;">
<th></th>
<th>Sales</th>
<th>Profit</th>
<th>Profit Margin %</th>
</tr>
<tr>
<th>Category</th>
<th></th>
<th></th>
<th></th>
</tr>
</thead>
<tbody>
<tr>
<th>Furniture</th>
<td>279963.50</td>
<td>12659.74</td>
<td>4.52</td>
</tr>
<tr>
<th>Office Supplies</th>
<td>32291.96</td>
<td>1517.82</td>
<td>4.70</td>
</tr>
<tr>
<th>Technology</th>
<td>399290.18</td>
<td>15956.50</td>
<td>4.00</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=ad20ef30">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [7]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Sales and Profit by Region</span>
<span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Region'</span><span class="p">)[[</span><span class="s1">'Sales'</span><span class="p">,</span><span class="s1">'Profit'</span><span class="p">]]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">round</span><span class="p">(</span><span class="mi">2</span><span class="p">)</span><span class="o">.</span><span class="n">sort_values</span><span class="p">(</span><span class="s1">'Sales'</span><span class="p">,</span> <span class="n">ascending</span><span class="o">=</span><span class="kc">False</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child jp-OutputArea-executeResult">
<div class="jp-OutputPrompt jp-OutputArea-prompt">Out[7]:</div>
<div class="jp-RenderedHTMLCommon jp-RenderedHTML jp-OutputArea-output jp-OutputArea-executeResult" data-mime-type="text/html" tabindex="0">
<div>
<style scoped="">
    .dataframe tbody tr th:only-of-type {
        vertical-align: middle;
    }

    .dataframe tbody tr th {
        vertical-align: top;
    }

    .dataframe thead th {
        text-align: right;
    }
</style>
<table border="1" class="dataframe">
<thead>
<tr style="text-align: right;">
<th></th>
<th>Sales</th>
<th>Profit</th>
</tr>
<tr>
<th>Region</th>
<th></th>
<th></th>
</tr>
</thead>
<tbody>
<tr>
<th>West</th>
<td>192545.13</td>
<td>9237.26</td>
</tr>
<tr>
<th>East</th>
<td>174824.08</td>
<td>7645.49</td>
</tr>
<tr>
<th>South</th>
<td>173134.71</td>
<td>5920.68</td>
</tr>
<tr>
<th>Central</th>
<td>171041.72</td>
<td>7330.63</td>
</tr>
</tbody>
</table>
</div>
</div>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=4253ebb9">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [8]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Top 5 Sub-Categories by Revenue</span>
<span class="n">top5</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Sub-Category'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">sort_values</span><span class="p">(</span><span class="n">ascending</span><span class="o">=</span><span class="kc">False</span><span class="p">)</span><span class="o">.</span><span class="n">head</span><span class="p">(</span><span class="mi">5</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"Top 5 Sub-Categories:"</span><span class="p">)</span>
<span class="k">for</span> <span class="n">i</span><span class="p">,</span> <span class="p">(</span><span class="n">name</span><span class="p">,</span> <span class="n">val</span><span class="p">)</span> <span class="ow">in</span> <span class="nb">enumerate</span><span class="p">(</span><span class="n">top5</span><span class="o">.</span><span class="n">items</span><span class="p">(),</span> <span class="mi">1</span><span class="p">):</span>
    <span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  </span><span class="si">{</span><span class="n">i</span><span class="si">}</span><span class="s2">. </span><span class="si">{</span><span class="n">name</span><span class="si">:</span><span class="s2">&lt;20</span><span class="si">}</span><span class="s2"> $</span><span class="si">{</span><span class="n">val</span><span class="si">:</span><span class="s2">,.2f</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>Top 5 Sub-Categories:</pre>
</div>
</div>
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>
  1. Phones               $104,740.53
  2. Copiers              $104,158.90
  3. Machines             $97,767.75
  4. Accessories          $92,623.00
  5. Bookcases            $75,285.95
</pre>
</div>
</div>
</div>
</div>
</div>
<div class="jp-Cell jp-MarkdownCell jp-Notebook-cell" id="cell-id=25fac877">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea"><div class="jp-InputPrompt jp-InputArea-prompt">
</div><div class="jp-RenderedHTMLCommon jp-RenderedMarkdown jp-MarkdownOutput" data-mime-type="text/markdown">
<h2 id="%F0%9F%93%8A-Step-4-%E2%80%94-Visualizations">📊 Step 4 — Visualizations<a class="anchor-link" href="#%F0%9F%93%8A-Step-4-%E2%80%94-Visualizations">¶</a></h2><p>I created <strong>9 charts</strong> to clearly show the findings from the data.
Each chart answers a specific question about the sales data.</p>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=8e2b7723">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [9]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Creating all 9 charts in one dashboard</span>
<span class="n">sns</span><span class="o">.</span><span class="n">set_theme</span><span class="p">(</span><span class="n">style</span><span class="o">=</span><span class="s1">'whitegrid'</span><span class="p">)</span>
<span class="n">plt</span><span class="o">.</span><span class="n">rcParams</span><span class="o">.</span><span class="n">update</span><span class="p">({</span>
    <span class="s1">'font.family'</span>     <span class="p">:</span> <span class="s1">'DejaVu Sans'</span><span class="p">,</span>
    <span class="s1">'axes.titlesize'</span>  <span class="p">:</span> <span class="mi">12</span><span class="p">,</span>
    <span class="s1">'axes.titleweight'</span><span class="p">:</span> <span class="s1">'bold'</span><span class="p">,</span>
<span class="p">})</span>

<span class="n">my_colors</span>  <span class="o">=</span> <span class="p">[</span><span class="s1">'#2874A6'</span><span class="p">,</span> <span class="s1">'#1A8A5A'</span><span class="p">,</span> <span class="s1">'#C0392B'</span><span class="p">,</span> <span class="s1">'#8E44AD'</span><span class="p">]</span>
<span class="n">cat_colors</span> <span class="o">=</span> <span class="p">{</span>
    <span class="s1">'Technology'</span>      <span class="p">:</span> <span class="s1">'#2874A6'</span><span class="p">,</span>
    <span class="s1">'Furniture'</span>       <span class="p">:</span> <span class="s1">'#1A8A5A'</span><span class="p">,</span>
    <span class="s1">'Office Supplies'</span> <span class="p">:</span> <span class="s1">'#E67E22'</span><span class="p">,</span>
<span class="p">}</span>

<span class="n">fig</span> <span class="o">=</span> <span class="n">plt</span><span class="o">.</span><span class="n">figure</span><span class="p">(</span><span class="n">figsize</span><span class="o">=</span><span class="p">(</span><span class="mi">18</span><span class="p">,</span> <span class="mi">20</span><span class="p">))</span>
<span class="n">fig</span><span class="o">.</span><span class="n">suptitle</span><span class="p">(</span>
    <span class="s1">'Sales Data Analysis — Superstore Dataset</span><span class="se">\n</span><span class="s1">'</span>
    <span class="s1">'Gokula Lakshmi  |  Ramco Institute of Technology  |  Infobyte Internship'</span><span class="p">,</span>
    <span class="n">fontsize</span><span class="o">=</span><span class="mi">14</span><span class="p">,</span> <span class="n">fontweight</span><span class="o">=</span><span class="s1">'bold'</span><span class="p">,</span> <span class="n">y</span><span class="o">=</span><span class="mf">0.98</span><span class="p">,</span> <span class="n">color</span><span class="o">=</span><span class="s1">'#1a1a2e'</span>
<span class="p">)</span>

<span class="c1"># Chart 1 : Monthly Sales Trend</span>
<span class="n">ax1</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">1</span><span class="p">)</span>
<span class="n">monthly</span>   <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">([</span><span class="s1">'Year'</span><span class="p">,</span> <span class="s1">'Month'</span><span class="p">])[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">reset_index</span><span class="p">()</span>
<span class="n">yr_colors</span> <span class="o">=</span> <span class="p">[</span><span class="s1">'#2874A6'</span><span class="p">,</span> <span class="s1">'#1A8A5A'</span><span class="p">,</span> <span class="s1">'#C0392B'</span><span class="p">]</span>
<span class="k">for</span> <span class="n">i</span><span class="p">,</span> <span class="p">(</span><span class="n">yr</span><span class="p">,</span> <span class="n">grp</span><span class="p">)</span> <span class="ow">in</span> <span class="nb">enumerate</span><span class="p">(</span><span class="n">monthly</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Year'</span><span class="p">)):</span>
    <span class="n">ax1</span><span class="o">.</span><span class="n">plot</span><span class="p">(</span><span class="n">grp</span><span class="p">[</span><span class="s1">'Month'</span><span class="p">],</span> <span class="n">grp</span><span class="p">[</span><span class="s1">'Sales'</span><span class="p">],</span> <span class="n">marker</span><span class="o">=</span><span class="s1">'o'</span><span class="p">,</span> <span class="n">label</span><span class="o">=</span><span class="nb">str</span><span class="p">(</span><span class="n">yr</span><span class="p">),</span>
             <span class="n">color</span><span class="o">=</span><span class="n">yr_colors</span><span class="p">[</span><span class="n">i</span><span class="p">],</span> <span class="n">linewidth</span><span class="o">=</span><span class="mi">2</span><span class="p">,</span> <span class="n">markersize</span><span class="o">=</span><span class="mi">4</span><span class="p">)</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Monthly Sales Trend by Year'</span><span class="p">)</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Month'</span><span class="p">);</span> <span class="n">ax1</span><span class="o">.</span><span class="n">set_ylabel</span><span class="p">(</span><span class="s1">'Total Sales ($)'</span><span class="p">)</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">set_xticks</span><span class="p">(</span><span class="nb">range</span><span class="p">(</span><span class="mi">1</span><span class="p">,</span><span class="mi">13</span><span class="p">))</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">set_xticklabels</span><span class="p">([</span><span class="s1">'Jan'</span><span class="p">,</span><span class="s1">'Feb'</span><span class="p">,</span><span class="s1">'Mar'</span><span class="p">,</span><span class="s1">'Apr'</span><span class="p">,</span><span class="s1">'May'</span><span class="p">,</span><span class="s1">'Jun'</span><span class="p">,</span>
                     <span class="s1">'Jul'</span><span class="p">,</span><span class="s1">'Aug'</span><span class="p">,</span><span class="s1">'Sep'</span><span class="p">,</span><span class="s1">'Oct'</span><span class="p">,</span><span class="s1">'Nov'</span><span class="p">,</span><span class="s1">'Dec'</span><span class="p">],</span> <span class="n">fontsize</span><span class="o">=</span><span class="mi">7</span><span class="p">)</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">legend</span><span class="p">(</span><span class="n">title</span><span class="o">=</span><span class="s1">'Year'</span><span class="p">,</span> <span class="n">fontsize</span><span class="o">=</span><span class="mi">8</span><span class="p">)</span>
<span class="n">ax1</span><span class="o">.</span><span class="n">yaxis</span><span class="o">.</span><span class="n">set_major_formatter</span><span class="p">(</span><span class="n">mticker</span><span class="o">.</span><span class="n">FuncFormatter</span><span class="p">(</span><span class="k">lambda</span> <span class="n">x</span><span class="p">,</span><span class="n">_</span><span class="p">:</span> <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">x</span><span class="o">/</span><span class="mi">1000</span><span class="si">:</span><span class="s1">.0f</span><span class="si">}</span><span class="s1">K'</span><span class="p">))</span>

<span class="c1"># Chart 2 : Sales by Category</span>
<span class="n">ax2</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">2</span><span class="p">)</span>
<span class="n">cat_sales</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Category'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">sort_values</span><span class="p">()</span>
<span class="n">bars</span> <span class="o">=</span> <span class="n">ax2</span><span class="o">.</span><span class="n">barh</span><span class="p">(</span><span class="n">cat_sales</span><span class="o">.</span><span class="n">index</span><span class="p">,</span> <span class="n">cat_sales</span><span class="o">.</span><span class="n">values</span><span class="p">,</span>
                <span class="n">color</span><span class="o">=</span><span class="p">[</span><span class="n">cat_colors</span><span class="p">[</span><span class="n">c</span><span class="p">]</span> <span class="k">for</span> <span class="n">c</span> <span class="ow">in</span> <span class="n">cat_sales</span><span class="o">.</span><span class="n">index</span><span class="p">],</span>
                <span class="n">edgecolor</span><span class="o">=</span><span class="s1">'white'</span><span class="p">,</span> <span class="n">height</span><span class="o">=</span><span class="mf">0.5</span><span class="p">)</span>
<span class="n">ax2</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Total Sales by Category'</span><span class="p">);</span> <span class="n">ax2</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Total Sales ($)'</span><span class="p">)</span>
<span class="k">for</span> <span class="n">bar</span> <span class="ow">in</span> <span class="n">bars</span><span class="p">:</span>
    <span class="n">ax2</span><span class="o">.</span><span class="n">text</span><span class="p">(</span><span class="n">bar</span><span class="o">.</span><span class="n">get_width</span><span class="p">()</span><span class="o">+</span><span class="mi">500</span><span class="p">,</span> <span class="n">bar</span><span class="o">.</span><span class="n">get_y</span><span class="p">()</span><span class="o">+</span><span class="n">bar</span><span class="o">.</span><span class="n">get_height</span><span class="p">()</span><span class="o">/</span><span class="mi">2</span><span class="p">,</span>
             <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">bar</span><span class="o">.</span><span class="n">get_width</span><span class="p">()</span><span class="si">:</span><span class="s1">,.0f</span><span class="si">}</span><span class="s1">'</span><span class="p">,</span> <span class="n">va</span><span class="o">=</span><span class="s1">'center'</span><span class="p">,</span> <span class="n">fontsize</span><span class="o">=</span><span class="mi">9</span><span class="p">)</span>
<span class="n">ax2</span><span class="o">.</span><span class="n">xaxis</span><span class="o">.</span><span class="n">set_major_formatter</span><span class="p">(</span><span class="n">mticker</span><span class="o">.</span><span class="n">FuncFormatter</span><span class="p">(</span><span class="k">lambda</span> <span class="n">x</span><span class="p">,</span><span class="n">_</span><span class="p">:</span> <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">x</span><span class="o">/</span><span class="mi">1000</span><span class="si">:</span><span class="s1">.0f</span><span class="si">}</span><span class="s1">K'</span><span class="p">))</span>

<span class="c1"># Chart 3 : Profit by Category</span>
<span class="n">ax3</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">)</span>
<span class="n">cat_profit</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Category'</span><span class="p">)[</span><span class="s1">'Profit'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">sort_values</span><span class="p">()</span>
<span class="n">ax3</span><span class="o">.</span><span class="n">barh</span><span class="p">(</span><span class="n">cat_profit</span><span class="o">.</span><span class="n">index</span><span class="p">,</span> <span class="n">cat_profit</span><span class="o">.</span><span class="n">values</span><span class="p">,</span>
         <span class="n">color</span><span class="o">=</span><span class="p">[</span><span class="s1">'#C0392B'</span> <span class="k">if</span> <span class="n">v</span><span class="o">&lt;</span><span class="mi">0</span> <span class="k">else</span> <span class="s1">'#1A8A5A'</span> <span class="k">for</span> <span class="n">v</span> <span class="ow">in</span> <span class="n">cat_profit</span><span class="o">.</span><span class="n">values</span><span class="p">],</span>
         <span class="n">edgecolor</span><span class="o">=</span><span class="s1">'white'</span><span class="p">,</span> <span class="n">height</span><span class="o">=</span><span class="mf">0.5</span><span class="p">)</span>
<span class="n">ax3</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Total Profit by Category'</span><span class="p">);</span> <span class="n">ax3</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Total Profit ($)'</span><span class="p">)</span>
<span class="n">ax3</span><span class="o">.</span><span class="n">axvline</span><span class="p">(</span><span class="mi">0</span><span class="p">,</span> <span class="n">color</span><span class="o">=</span><span class="s1">'gray'</span><span class="p">,</span> <span class="n">linestyle</span><span class="o">=</span><span class="s1">'--'</span><span class="p">,</span> <span class="n">linewidth</span><span class="o">=</span><span class="mf">0.8</span><span class="p">)</span>
<span class="n">ax3</span><span class="o">.</span><span class="n">xaxis</span><span class="o">.</span><span class="n">set_major_formatter</span><span class="p">(</span><span class="n">mticker</span><span class="o">.</span><span class="n">FuncFormatter</span><span class="p">(</span><span class="k">lambda</span> <span class="n">x</span><span class="p">,</span><span class="n">_</span><span class="p">:</span> <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">x</span><span class="o">/</span><span class="mi">1000</span><span class="si">:</span><span class="s1">.0f</span><span class="si">}</span><span class="s1">K'</span><span class="p">))</span>

<span class="c1"># Chart 4 : Quarterly Sales</span>
<span class="n">ax4</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">4</span><span class="p">)</span>
<span class="n">quarterly</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Quarter'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">reset_index</span><span class="p">()</span><span class="o">.</span><span class="n">sort_values</span><span class="p">(</span><span class="s1">'Quarter'</span><span class="p">)</span>
<span class="n">ax4</span><span class="o">.</span><span class="n">bar</span><span class="p">(</span><span class="n">quarterly</span><span class="p">[</span><span class="s1">'Quarter'</span><span class="p">],</span> <span class="n">quarterly</span><span class="p">[</span><span class="s1">'Sales'</span><span class="p">],</span>
        <span class="n">color</span><span class="o">=</span><span class="n">sns</span><span class="o">.</span><span class="n">color_palette</span><span class="p">(</span><span class="s1">'Blues_d'</span><span class="p">,</span> <span class="nb">len</span><span class="p">(</span><span class="n">quarterly</span><span class="p">)),</span> <span class="n">edgecolor</span><span class="o">=</span><span class="s1">'white'</span><span class="p">)</span>
<span class="n">ax4</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Quarterly Revenue Trend'</span><span class="p">)</span>
<span class="n">ax4</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Quarter'</span><span class="p">);</span> <span class="n">ax4</span><span class="o">.</span><span class="n">set_ylabel</span><span class="p">(</span><span class="s1">'Sales ($)'</span><span class="p">)</span>
<span class="n">ax4</span><span class="o">.</span><span class="n">tick_params</span><span class="p">(</span><span class="n">axis</span><span class="o">=</span><span class="s1">'x'</span><span class="p">,</span> <span class="n">rotation</span><span class="o">=</span><span class="mi">45</span><span class="p">,</span> <span class="n">labelsize</span><span class="o">=</span><span class="mi">7</span><span class="p">)</span>
<span class="n">ax4</span><span class="o">.</span><span class="n">yaxis</span><span class="o">.</span><span class="n">set_major_formatter</span><span class="p">(</span><span class="n">mticker</span><span class="o">.</span><span class="n">FuncFormatter</span><span class="p">(</span><span class="k">lambda</span> <span class="n">x</span><span class="p">,</span><span class="n">_</span><span class="p">:</span> <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">x</span><span class="o">/</span><span class="mi">1000</span><span class="si">:</span><span class="s1">.0f</span><span class="si">}</span><span class="s1">K'</span><span class="p">))</span>

<span class="c1"># Chart 5 : Regional Sales Pie</span>
<span class="n">ax5</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">5</span><span class="p">)</span>
<span class="n">reg_sales</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Region'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span>
<span class="n">ax5</span><span class="o">.</span><span class="n">pie</span><span class="p">(</span><span class="n">reg_sales</span><span class="p">,</span> <span class="n">labels</span><span class="o">=</span><span class="n">reg_sales</span><span class="o">.</span><span class="n">index</span><span class="p">,</span> <span class="n">autopct</span><span class="o">=</span><span class="s1">'</span><span class="si">%1.1f%%</span><span class="s1">'</span><span class="p">,</span>
        <span class="n">colors</span><span class="o">=</span><span class="n">my_colors</span><span class="p">,</span> <span class="n">startangle</span><span class="o">=</span><span class="mi">140</span><span class="p">,</span>
        <span class="n">wedgeprops</span><span class="o">=</span><span class="p">{</span><span class="s1">'edgecolor'</span><span class="p">:</span><span class="s1">'white'</span><span class="p">,</span><span class="s1">'linewidth'</span><span class="p">:</span><span class="mi">2</span><span class="p">})</span>
<span class="n">ax5</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Sales Share by Region'</span><span class="p">)</span>

<span class="c1"># Chart 6 : Customer Segment Pie</span>
<span class="n">ax6</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">6</span><span class="p">)</span>
<span class="n">seg_sales</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Segment'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span>
<span class="n">ax6</span><span class="o">.</span><span class="n">pie</span><span class="p">(</span><span class="n">seg_sales</span><span class="p">,</span> <span class="n">labels</span><span class="o">=</span><span class="n">seg_sales</span><span class="o">.</span><span class="n">index</span><span class="p">,</span> <span class="n">autopct</span><span class="o">=</span><span class="s1">'</span><span class="si">%1.1f%%</span><span class="s1">'</span><span class="p">,</span>
        <span class="n">colors</span><span class="o">=</span><span class="p">[</span><span class="s1">'#2874A6'</span><span class="p">,</span><span class="s1">'#E67E22'</span><span class="p">,</span><span class="s1">'#8E44AD'</span><span class="p">],</span> <span class="n">startangle</span><span class="o">=</span><span class="mi">90</span><span class="p">,</span>
        <span class="n">wedgeprops</span><span class="o">=</span><span class="p">{</span><span class="s1">'edgecolor'</span><span class="p">:</span><span class="s1">'white'</span><span class="p">,</span><span class="s1">'linewidth'</span><span class="p">:</span><span class="mi">2</span><span class="p">})</span>
<span class="n">ax6</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Sales by Customer Segment'</span><span class="p">)</span>

<span class="c1"># Chart 7 : Top Sub-Categories</span>
<span class="n">ax7</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">7</span><span class="p">)</span>
<span class="n">top8</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Sub-Category'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">sort_values</span><span class="p">(</span><span class="n">ascending</span><span class="o">=</span><span class="kc">False</span><span class="p">)</span><span class="o">.</span><span class="n">head</span><span class="p">(</span><span class="mi">8</span><span class="p">)</span>
<span class="n">sns</span><span class="o">.</span><span class="n">barplot</span><span class="p">(</span><span class="n">x</span><span class="o">=</span><span class="n">top8</span><span class="o">.</span><span class="n">values</span><span class="p">,</span> <span class="n">y</span><span class="o">=</span><span class="n">top8</span><span class="o">.</span><span class="n">index</span><span class="p">,</span> <span class="n">palette</span><span class="o">=</span><span class="s1">'Blues_d'</span><span class="p">,</span> <span class="n">ax</span><span class="o">=</span><span class="n">ax7</span><span class="p">)</span>
<span class="n">ax7</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Top 8 Sub-Categories by Sales'</span><span class="p">);</span> <span class="n">ax7</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Total Sales ($)'</span><span class="p">)</span>
<span class="n">ax7</span><span class="o">.</span><span class="n">xaxis</span><span class="o">.</span><span class="n">set_major_formatter</span><span class="p">(</span><span class="n">mticker</span><span class="o">.</span><span class="n">FuncFormatter</span><span class="p">(</span><span class="k">lambda</span> <span class="n">x</span><span class="p">,</span><span class="n">_</span><span class="p">:</span> <span class="sa">f</span><span class="s1">'$</span><span class="si">{</span><span class="n">x</span><span class="o">/</span><span class="mi">1000</span><span class="si">:</span><span class="s1">.0f</span><span class="si">}</span><span class="s1">K'</span><span class="p">))</span>

<span class="c1"># Chart 8 : Discount vs Profit</span>
<span class="n">ax8</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">8</span><span class="p">)</span>
<span class="n">sample</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">sample</span><span class="p">(</span><span class="mi">400</span><span class="p">,</span> <span class="n">random_state</span><span class="o">=</span><span class="mi">10</span><span class="p">)</span>
<span class="k">for</span> <span class="n">cat</span><span class="p">,</span> <span class="n">grp</span> <span class="ow">in</span> <span class="n">sample</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Category'</span><span class="p">):</span>
    <span class="n">ax8</span><span class="o">.</span><span class="n">scatter</span><span class="p">(</span><span class="n">grp</span><span class="p">[</span><span class="s1">'Discount'</span><span class="p">],</span> <span class="n">grp</span><span class="p">[</span><span class="s1">'Profit'</span><span class="p">],</span>
                <span class="n">alpha</span><span class="o">=</span><span class="mf">0.5</span><span class="p">,</span> <span class="n">color</span><span class="o">=</span><span class="n">cat_colors</span><span class="p">[</span><span class="n">cat</span><span class="p">],</span> <span class="n">label</span><span class="o">=</span><span class="n">cat</span><span class="p">,</span> <span class="n">s</span><span class="o">=</span><span class="mi">20</span><span class="p">)</span>
<span class="n">ax8</span><span class="o">.</span><span class="n">axhline</span><span class="p">(</span><span class="mi">0</span><span class="p">,</span> <span class="n">color</span><span class="o">=</span><span class="s1">'red'</span><span class="p">,</span> <span class="n">linestyle</span><span class="o">=</span><span class="s1">'--'</span><span class="p">,</span> <span class="n">linewidth</span><span class="o">=</span><span class="mi">1</span><span class="p">)</span>
<span class="n">ax8</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Discount vs Profit'</span><span class="p">)</span>
<span class="n">ax8</span><span class="o">.</span><span class="n">set_xlabel</span><span class="p">(</span><span class="s1">'Discount Rate'</span><span class="p">);</span> <span class="n">ax8</span><span class="o">.</span><span class="n">set_ylabel</span><span class="p">(</span><span class="s1">'Profit ($)'</span><span class="p">)</span>
<span class="n">ax8</span><span class="o">.</span><span class="n">legend</span><span class="p">(</span><span class="n">fontsize</span><span class="o">=</span><span class="mi">8</span><span class="p">)</span>

<span class="c1"># Chart 9 : Sales Heatmap</span>
<span class="n">ax9</span> <span class="o">=</span> <span class="n">fig</span><span class="o">.</span><span class="n">add_subplot</span><span class="p">(</span><span class="mi">3</span><span class="p">,</span> <span class="mi">3</span><span class="p">,</span> <span class="mi">9</span><span class="p">)</span>
<span class="n">heat_data</span> <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">pivot_table</span><span class="p">(</span><span class="n">values</span><span class="o">=</span><span class="s1">'Sales'</span><span class="p">,</span> <span class="n">index</span><span class="o">=</span><span class="s1">'Year'</span><span class="p">,</span> <span class="n">columns</span><span class="o">=</span><span class="s1">'Month'</span><span class="p">,</span> <span class="n">aggfunc</span><span class="o">=</span><span class="s1">'sum'</span><span class="p">)</span>
<span class="n">heat_data</span><span class="o">.</span><span class="n">columns</span> <span class="o">=</span> <span class="p">[</span><span class="s1">'Jan'</span><span class="p">,</span><span class="s1">'Feb'</span><span class="p">,</span><span class="s1">'Mar'</span><span class="p">,</span><span class="s1">'Apr'</span><span class="p">,</span><span class="s1">'May'</span><span class="p">,</span><span class="s1">'Jun'</span><span class="p">,</span><span class="s1">'Jul'</span><span class="p">,</span><span class="s1">'Aug'</span><span class="p">,</span><span class="s1">'Sep'</span><span class="p">,</span><span class="s1">'Oct'</span><span class="p">,</span><span class="s1">'Nov'</span><span class="p">,</span><span class="s1">'Dec'</span><span class="p">]</span>
<span class="n">sns</span><span class="o">.</span><span class="n">heatmap</span><span class="p">(</span><span class="n">heat_data</span><span class="p">,</span> <span class="n">annot</span><span class="o">=</span><span class="kc">True</span><span class="p">,</span> <span class="n">fmt</span><span class="o">=</span><span class="s1">'.0f'</span><span class="p">,</span> <span class="n">cmap</span><span class="o">=</span><span class="s1">'YlOrRd'</span><span class="p">,</span> <span class="n">ax</span><span class="o">=</span><span class="n">ax9</span><span class="p">,</span>
            <span class="n">linewidths</span><span class="o">=</span><span class="mf">0.5</span><span class="p">,</span> <span class="n">cbar_kws</span><span class="o">=</span><span class="p">{</span><span class="s1">'shrink'</span><span class="p">:</span><span class="mf">0.8</span><span class="p">})</span>
<span class="n">ax9</span><span class="o">.</span><span class="n">set_title</span><span class="p">(</span><span class="s1">'Sales Heatmap — Month vs Year'</span><span class="p">)</span>

<span class="n">plt</span><span class="o">.</span><span class="n">tight_layout</span><span class="p">(</span><span class="n">rect</span><span class="o">=</span><span class="p">[</span><span class="mi">0</span><span class="p">,</span> <span class="mi">0</span><span class="p">,</span> <span class="mi">1</span><span class="p">,</span> <span class="mf">0.96</span><span class="p">])</span>
<span class="n">plt</span><span class="o">.</span><span class="n">savefig</span><span class="p">(</span><span class="s1">'sales_analysis_dashboard.png'</span><span class="p">,</span> <span class="n">dpi</span><span class="o">=</span><span class="mi">120</span><span class="p">,</span> <span class="n">bbox_inches</span><span class="o">=</span><span class="s1">'tight'</span><span class="p">,</span> <span class="n">facecolor</span><span class="o">=</span><span class="s1">'white'</span><span class="p">)</span>
<span class="n">plt</span><span class="o">.</span><span class="n">show</span><span class="p">()</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"✅ All 9 charts saved!"</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedImage jp-OutputArea-output" tabindex="0">
<img alt="No description has been provided for this image" class="" src="data:image/png;base64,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mDBhOEqWLA4tLRkqVCiLhQv/h0mTRkuWTa/30IgR/SXTTM+Zti5d2uL8+YMYPNgBZctaQUdHGzo62ihbtjQGDuyF8+edM+xtW6JEMZw+7QQHh64wMzOFtrYWqle3xoYNSzF+/PA01ylSxATdu3/Zpo6ONnr0SHsfWXmm6erqYv/+zdi4cRlatWoKc3MzUWcsW7Y0OnVqgz/+mJ+qvvit/fHHAjg4dIW5uVm6vcrbt2+FK1eOYMyYwahatRL09fWgoaEBU1MT1KtXC+PGDcPx47tRurTlNynz2LHDMHLkQNSta4MSJYpBS0sGbW0tlClTCg4OXXH6tBNq167xTcoCAL/9Ngu//z4blSuXh7a2FooXN8fIkQNx8OC2TMdAJSIiooJPTa58hZ6IiIiIqIBbtWozVq/eAgeHrli7dnF+F4eIqMCIiYlNs8F+0aJV4kUbfX09eHjcEOPzqfr3X3d07apI+1miRDG4uv4DDQ2NXCufs/MJTJs2Hw0b2uLw4R25tt3vxYYNO0Sazm7d2mPTpuX5XCIqiG7fvg8Hhy+98O/ePfvNgptERET07TFFJxEREREREVEh5+AwCmXKlIKdXV1YWBRHeHgErl27jePHz4llBg3qLQnuxcbG4eFDd4SHR+DPP7eL+UOG9MnV4B7lTEBAEF6+9IGv70ds2bJHzB8+vF8+loqIiIiICgoG+IiIiIiIiIgKubi4eBw/fk4S0FP1ww9NMXPmT5J5gYFBkt4+AFCmTCmMGpX5+JWU965evYVp0+ZL5nXu3Bb169fJpxIRERERUUHCAB8RERERERFRITd8eD+cOXMRz569QlhYOORyOYoUMUWtWtXQs2dndOrUOsP1zcxM0bixHebMmfJNxrGlrFNXV0fJksXRvXt7TJ36bcd5JSIiIqKCiwE+IiIiIiIiokJuwICeGDCgZ7bWKV3aEn5+j/OoRPS1+vbthr59u+V3MagQadSoPu9pIiKi74iaXC6X53chiIiIiIiIiIiIiIiIiChr1PO7AERERERERERERERERESUdQzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BEREREREREREREREREVIgzwERERERERERERERERERUiDPARERERERERERERERERFSIM8BF9x1q1agVra2tYW1tnuqyvr69YdvDgwd+gdLlj8ODBoty+vr75XZxCR3nuWrVqlemys2bNEsvfu3fvG5SOiIio8MhOvSsvHT16VJRj/fr1+VIG1s+IiIgoMwWl7pRVgYGBmDFjBpo0aYIqVarA2toau3btyvW6V3baaYjov08zvwtAVJitX78eGzZsENONGzfGzp07Jct4eHigV69eknnu7u7Q1tbO8/Ldu3cPrq6uAIDWrVujatWqeb7PnHr06BEcHR3h5uaGiIgIGBgYoGjRoqhSpQpatmyJzp0753cRs+3o0aOYPXt2lpa1s7PD3r1787hE/x0XL17ExIkTAQDa2to4c+YMSpcuLT4PDw9Hu3btEBoaCgCYPXs2hg0blh9FJSKib6BVq1bw8/PL0rJ79uyBvb19lpa9dOkSvLy8AAA9evRAqVKlclzG7AoPD8fmzZtx5coVfPjwATKZDKampihbtixq1KiBsWPHQk9P75uV57/i9u3bOHjwINzc3BAcHAwDAwNYWlqiRYsW6NmzJywsLLK9zcJU5yYiIgL+e3Wn9Npf9PT0ULZsWXTu3BlDhgyBTCbLszLMmjULN2/ezPLyXl5euHTpEgBFm1BWz3F+SUhIwIkTJ3D27Fl4eXkhMjISRYsWRdmyZdG+fXt07twZBgYG2d7u0aNHxbU4dOhQGBkZ5XbRif7TGOAjykV37tyBn58fLC0txbyDBw/mW3lcXV1FANLS0rLANjbcuXMHo0aNQmJiopgXFhaGsLAwvHr1CsHBwYUywEd5p02bNmjRogWuXbuGuLg4LFmyBJs3bxafr127VgT3qlatWqh6nRIRUcFx6dIlHDt2DICi4eVbNVLFxsZiwIABePXqlZiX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RERERP9hsbGxSEhIyO9iEBERFRoM8FG+WrBgARISErB06dJUn61evRqhoaFYvHgx04ESERERERERERERERH9P0ZNKF+VLl0aEyZMwOnTp3Hz5k0x393dHQcOHMCwYcNQpUqVPC1DXFwcewgSEREREREREREREVGhwQAf5bvhw4fD2toav/76K+Li4pCUlISFCxfCwsICEydOhLe3NyZNmgQ7OzvUrFkTPXv2xOXLlyXbCAsLw/Lly9GlSxfUqVMHdevWxahRo/Ds2TPJcq6urqhbty7Onj2LNWvWoGnTpqhVqxY+f/78LQ+ZiIiIiIiIiIhUqKurQ01NLb+LQUREVGho5ncBiDQ1NbF48WL069cPmzZtQpEiReDp6Ynt27fD19cX/fv3R/HixTF69Gjo6enh3LlzmDBhAtavX482bdoAAN6/f49Lly6hffv2KFWqFIKCguDs7IxBgwbhzJkzKF68uGSfmzdvhpaWFkaOHIn4+HjIZLL8OHQiIiIiIiIiIgKgq6sLLS2t/C4GERFRocEAHxUItWrVwoABA7Bjxw7IZDJ07twZTZs2xbBhw1CyZEkcOXJEVPIGDBiA/v37Y+XKlSLAZ21tjfPnz0vG6uvWrRs6dOiAw4cPY8KECZL9xcfH4+jRo9DR0fl2B0lERERERERERGlKTExEUlJSfheDiIio0GCKTiowpk6dChMTE6irq2P27NkICwvD3bt30aFDB3z+/BkhISEICQlBaGgomjRpgjdv3uDTp08AAC0tLRHcS0pKQmhoKPT09FCuXDk8ffo01b66devG4B4RERERERERUQERFxeHxMTE/C4GERFRocEefFRgGBgYoFy5cggNDUXRokXh7u4OuVyOdevWYd26dWmuExwcjOLFiyM5ORl79uzB/v374evrK3njy8TEJNV6pUqVyqvDICIiIiIiIiIiIiIiylMM8FGBlZycDAAYMWIEmjZtmuYyVlZWAIAtW7Zg3bp16NWrFyZPngxjY2Ooq6tjyZIlkMvlqdbT1tbOu4ITERERERERERERERHlIQb4voFZs2Zh4sSJkl5jSUlJ2LlzJ65du4ZXr15BLpfD2toakydPhq2trWR9Pz8/rFq1Cq6uroiKikL58uUxZswYtGvXTiyzfv167Ny5E48ePZKsu2zZMuzatQuLFy+Gg4ND3h5oLitdujQAQCaToVGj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7hJHd4ihu8QRyhg8+30rE5PQa8plIYnDUygej6LKhmbbBAEorGzoVCxsz0lERERERK3RarVwcPQSERGRz/hrM4AUCgXGjh2L/v37Y+XKlXjhhRewc+dO7PSoiCgqKsK8efMwbNgwPProo83OcfToUaSmporJPZeBAweiuLi42f4xMTFYt24dEhISMHfuXJSUlPj/jhER9XDminJxbakog9DObM2eqo8uttk2iQTIbWE7ERERERFRVxgMBkgj808vIiKiTmGCL0AEoXlTAVfLzOpq5yyWsrIyzJkzB+np6Vi5ciUUCkWzYzIyMlBaWoqqqiqv7fv370evXr1avHZSUhLWr18PiUSCOXPmoLy8vMX9iIioOcHhgKWqwv211QprTVUbR/RcCyef5fW1BM4KvjO3ExERERERdZXZbAZ7fhAREfmOCb4Acc3I27NnDwwGAw4dOoT7778fKpUKI0eOhMlkwrx581BdXY077rgDR44cwZ49e7Bnzx4cOHBAPM/ll18OlUqFefPm4bPPPsP//vc/PPDAA/i///s/zJw5s9XrZ2ZmYt26daitrcWtt96K+vr6YNxtIqKwZ62pApra+bqY9aUhiia0pgzJwsCMePHr3JQYrJw1BpOHZIUuKCIiIiIiIiIiIuIMvkC55JJLsGXLFmzcuBGVlZX4+uuv0a9fPzz//PPIzs7GiRMncOjQIQDAggULvI7t1asXPv/8cwBAeno6Nm3ahBUrVuDhhx+GyWRCTk4O/vnPf+LKK69sM4b+/ftj7dq1uOWWW3Dbbbdh/fr1Ps+HIyKKVOYWqp7NZXrEDIzMqjVXQbpMCmxZcDGio6NCGxARERERERERERExwRcokydPxuTJkwEA9957LxYtWoTMzEzx9szMTBw+fNincw0ePBgvvfRSm/ssXrwYixcvbrZ92LBh2LNnj++BExFFOEtlSwm+yKzgA4CKehMAIE4lh1TKhjlERERERBQYGo0GDv7JQURE5DO26CQiIvJgqShrts0UoQk+m92BykZngi9eIwtxNERERERE1JOp1WoITPARERH5jAm+IJg0aRJiY2NDHUaPZzabsXDhQkydOhVXXHEFbrnlFhQVFQEAKisrMXfuXEybNg1XX301fvjhB/G4++67Tzzmuuuuw969e8Xb3nrrLVx++eUYNGgQNm7cGOy7REQhYK5ooYIvQmfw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jDBkyBCcOXMGBw8eRExMDMqWLYt69eph9uzZMmuzfP/99/j+++8xY8YMGBoaYvDgwahevTqOHTsmV+8vv/yCX3/9FcuWLUOZMmUwffp0NGvWTKaMpaUlJk6ciLlz5+L58+eoVasWVq9eLa4xkxfm5ubYsmULFi5ciPnz5yM6OhplypRB/fr14evrCwCws7PDiRMnMGvWLERHR8PS0hLt2rXLdloqdaOoNe2IiIiKE++fSuf9k5GREdK5+gkREVGeMcFHJZaVqewafIogTUvH0sMfR++NbV2PSQYqEMcqHxN618MKn+BzqmADR6vquP76Ca6/foKrLx/BqYJNrsclSVOx498nuP8qRm6fIABP3sqv/RASfld8XJwj+E5mmZ7Tpw7X3yP10rFjR3Ts2DHXci1btsx2asRLly7JbTt+/LjcNhcXFwQFBeVYv46ODkaNGiU33dXn6OjoYOjQoRg6dGiuZS0sLLBs2TK57d99953ctqpVq2LDhg251unt7Q1vb+8c9396HmbPni1XxtLSMsdv2AOAs7MzVqxYkWssREREVHx4/1T67p+SkpIg4RA+IiKiPOP3YqjEssoyRecbBU3RuePSYzyPjAcANKpphUY1yyukXip96lb+mNC7ERapkDoDnFqKj4Ouyn/bM6vYxBSsPH4LLWfuxk875P/wzZSeLsgk1hKlybj6MmN9iOrm5WFlVDzTZKanCzh15wUAwEBHC+42VrkcQUREREREROokMTERGkzwERER5RkTfFRilTHWg+Z/a+MpYorOZGkafj9yS3w+trVjoeuk0quciT4qmGVMI3sz/D3S0gv/V0yn2o1goptR56675xCd9EGuzJvYRMzfdxU+P+/CggPXERmfLLP/0/GoqekCRqw5jXEbzuJNbCIuv3gIaXoaAMCjGKfnvB4WKcbqUas8dLU1czmCiIiIiIiIiIiIqORigq8YBAYGIjw8XG57cHAwJkyYgJYtW8LOzg4//fRTjnU8evQIX331FVxdXeHk5ITOnTsjODhY3L99+3bY2dnh/fv3MscFBQXBzs4OixcvVlyH1ISmhgbKGusBAN4oYIrOv0Me4tV/iUJve2s4Vc37/PVE2an33yi+hORUPH0XV+j6DHT00L1OUwBAUqoUf988Le579i4O07b9C99Zu7H65B18SE4FAGhIJGhTvwq2fe2HRQFNUMvKBNoaElQrawTb8qbi8Qevh6H9vH1Yff7jz51GlewLHXNenbz9cRRhcweue0mkzvz9/XHv3j1YWFh8ttzs2bOxd+/eYoqKiIiISHXx/omIiIiywzX4lOjMmTO4e/cuXF1dERMjv/5VpgcPHqBXr15o0qQJ5s2bB21tbdy6dQuJiZ9PWv3555/4+eefMXz4cIwZM0bR4asFKxMDvI5JROSHJEjT0gtcT0JKKlYc+zh6b4wfR+9R4dWrbIHDN8IAADfDo2Crn8sBedDPqQVWhx4CAGy4egyNy7th9cm7OHQ9DOnCx1GC2poa8HetgYHNaqNqWWMAgENFCzSxKYM7d+7A3t4e+vr62B36FHP2XEHUh2TEJUlx7NFNQCejjkbFOILvxH8JPokEaGbPBB8REREREVFJo6urC87QSURElHdM8BWR1NRULFq0CLt27cKbN2+wd+9eWFtbo2vXrhg2bBgAYNKkSQgMDAQAhISE5FjX1KlT0aRJEyxcuFDc1rhx48+2//fff2P69OkYMmQIxo0bV/gOqalypvpAGCAIwNvYRJjpfjoBYd78efa+OD1ga8fKsK9YPOuOUcnmWOXjKNBbEdGwralT6DprlakIj8r2OB92B4+jXqLzb39BS/qxHUNdLfT0qIWApnYoZ/L5jKJEIkGnBtXhVdsa8/ZewfZLD5GmHQUA0EgzwD/nXmB4CzPoaRftr5KIqA+4/yrjSxD1KpdBWWMFZEKJiIiIiIhIpRgYGCCdc40RERHlGRN8RSQoKAirVq3CuHHjcPnyZbRv3x6xsbF48eKFWEZDI/e7lkePHuHy5cv466+/8tz2tm3b8MMPP2DgwIGYOHFigeIvKaxMPyYCXsckwKycYb7riE1MweqTdwBkTGc4mqP3SEHqVDKHhkSCdEHAzYgodKlpVaj60tMFHL8dgfevygHIeM2m6D+FlrQsyhjpIqCpHXp61IKJfv4SieaGupjZoxFsqwr47kzGSFjNFAusOHYLB649wzR/V3jUKl+o2D9HdnrOikXWDhERERERESlPQkICNAo++RIREVGpwwRfEbl48SJcXFwwdOhQBAYGwtnZGZUqVcp3PdeuXQOQcZPTpUsX3Lt3D+XKlUO/fv0wePBgufK7d+/GnDlzEBAQgG+//bbQ/VB3ViYG4uPXMYmwK0CCb/3pe4hJTAEAdHSphhrlTBQWH5VuhrrasLEywYNXMXj4OhYpqZYFqiclNQ37rjzDqpN38PhNLAQYQlJGF4JmMlJ1X2NsW1sMaFK/0CPtYoTX4mOdtIxRgc/fxWPQyhPo1KAavu3gAnND3UK1kZ0TWRN8nJ6TiIiIiIioREpOTkbB5l0iIiIqnZjgKyLlypXDzZs38ebNm0LV8+7dOwDAxIkTMWDAAHz77bc4e/Ys5s2bB0NDQ/Ts2VOm/KxZs+Dp6Yn//e9/hWo3K0EQkJCQUKg6MtcLzG3dQEUz09cUH4e/i0FiJcN8xRH1IRnrTmeMhNLUkGBQUxu1PReqGIcqxKDsOBwqmOLBqxikpQt4Gp0M23zEkJCcip2hz7Dx3EO8jk0St0ugASvNmniFW4BEQIzGQ6RL7ZEgTcm1zs+di3PPPq5DubR7G6w9EYGrz98DAHZdfoqTd15gnF8dtK9fGRJJwf8syxrDh2QpLj7K+Dla3lQflUx1Cv0eLEgcyqQKcSgqBkEQCvXaICIiIiIiIiIiogxM8BWR4cOH4+LFi2jZsiX09PSgp6eHVq1awdPTM1/1pKdnzE3QuXNnjBgxAgDQqFEjvHr1CsuXL5dL8DVp0gTnzp3DoUOH4Ofnp5C+SKVS3LlzRyF1PX36VCH15FVi1MdEwJ2nEXA2S8lXHH9dfYuElDQAgHcNE8S+eo7YV4qJrbjPRU5UIQ5ViAFQThwWmh8Tc48ik/IUQ1xyGg7fj8KRB9GIT5Gdv8TOUh8d7M1hbW6FoedvIx0C/rx2HM0NakAzD9MCZ/o0jtT0NFx68QAAUEbXCBZJSRjvUQanrLSw6eo7JEjTEZOQgmk7ruDv4LsY5GqF8saFW1Pw6dOnuBgWB2laRh/rldPB3bt3C1VnQeNQBaoQhyJi0NEp/FqTREREREREREREpR0TfEXE2toae/bswfnz57Fw4UJcv34dmzdvhre3N5YtWwZNTc3cKwFgYpIxHWSjRo1ktnt4eGDPnj2Ij4+HkZGRuH3WrFmYPHkyJkyYABMTE3h4eBS6L9ra2qhZs2ah6khMTMTTp09RrVo16Ovr536AghhYxgMnwgEAadoGqFatWp7jeBubiGNbHwIAdLU0MLGTO8qZFD52ZZ0LVYxDFWJQdhwaZjFYeyljhNqjyKTPxvAqJhEbzz3EjsvPkCRNk9nnZVce/ZvUhFOVMuI275eXcPzpNUQmx+Olfgp8azjnGk9O5+Lqq8dISpMCADyqOMDBwQEAUMcB+KJZEn45eBOHb2ZMpXn7TSL+d+g5BnvZon/jWtDWyt8q6Vlj2Hz345cLOjZygH3NcvmqqzD4+lR8DA8fPlRgVEREREREVJLo6+sjnRN+EBER5RkTfEVIW1sbXl5e2L9/P0aNGoUHDx5g+PDhOHHiBFq2bJmnOmrVqvXZ/SkpslPuaWlpYcmSJRg4cCBGjhyJ9evXw9HRscB9AACJRAIDA4PcC+aBvr6+wurKi6rlP44UifyQIn4wnZc4gg7dRnJqxsihXp61UK18mc+Wz6/iPheqHIcqxKCsOOpW04OetiaSpGl4HJmUbQyPXsdg9ck72BP6FKnpgrhdU0OCdk5VMbi5PWzLm8nVPbBBKxx/mrGO55Y7Z9CpbuM8x/VpHNfePRUfN6lWV2ZfFQMDLOrvhdN3X+DH7ZfwIuoDUlLT8fvxuzh86wV+7OqGBtXzv76gjq4egh9kJD8NdLXg5VAZOlp5+3KEIpXm16eiY+D0nERERERElBM9PT0I/JOBiIgoz/I3rILyTBAEuW0NGjQAAERFReW5HicnJ5iZmeHcuXMy28+dOwdra2tYWFjIHWNgYICVK1eiYsWKGDp0KB49epTP6EsOAx0tGOtpAwDexOR97aiI9/H4JyTjvBnoamFIc4ciiY9IW1MDDhXNAQBvPkgR9SFZ3Hft+TuMWncG7efvx45LT8Tknp62Jvo2tsWhb9tjTi+PbJN7AOBd3RFVTDMSa6ee3sCTqILPL3s+7ONIukaVa2dbxqu2NfZMbItBzWpDUyPjr7JHr2PR97ejmLr1ImIScl8DMKub4VHi+Whcq7xSkntERERERERUPOLj46GRnns5IiIiysARfEVkwoQJsLe3h6urKxISEnD37l3s3LkTurq6cHNzAwBERETgxo0bADKmP3v+/DkOHjwIAGjdujWAjFGAo0ePxqxZs2BqagoXFxecOXMG+/btw/Tp03Ns39TUFKtXr0avXr0wePBgbNq0CRUqVCjiXqumcqb6iEuS4nVMYraJ1+z8dvSmuO5XQBM7WBjpFWWIVMqZ6H8caRqw8jQ6NaiOy0/f4uKjN5+U00ZvT1v0a2Kbp9ekhkQDfeu3wMzTmwEAG68dx/fevfMdX1p6Oi6G3wMAlDUwQU0L6xzLGuho4Zv2zmjvXA0/bL2Im+HvAQB/hzzC8VsRmNzJBW3qV8nTSK7T9z4mJJs7VMx33ERERERERKQ+pFIpOICPiIgo75jgKyJt2rTB5s2bsW7dOkRGRuLMmTOoVasWfvvtN1StWhUAEBISgsmTJ4vHnDlzBmfOnAEA3Lt3T9zet29fCIKA9evXY/ny5ahYsSKmT5+O7t27fzYGKysrrFmzBr1798bAgQPx119/ZTvir6SzMjHAo9exSE5NQ2yiNNfyT97EYuelpwAyEioDm2U/WolIEQ7fCMPJOy/E5y+iE/D7sVsyZcqZ6GOAlx2+cK8Jw/9GpOZVz3rNMD94K1LSUrHl5il806Qb9LR0cj8wiztvnyMuJWMErHul2nlKztlXNMfm0b7469wDLDx4HQnJqXgXn4QJf57DzstPMLVLQ1S0MPpsHWfuZyT4JBLAyz7npCIRERERERERERFRacMEXxHx9fWFr68vACAwMBCjRo1CpUqVZMr4+/vD398/T/X169cP/fr1y3F/TnVVq1ZNbnrP0sbKVF98/CYuKdfyS4/cQPp/I/0GNbOXGV1FpGi/HbkJCYDsxpZWszTGYG97dHSpVuDpKcsYmKCdrRt23DmHqMR47L0Xgm51muarjrxMz5kdTQ0N9Gtih5Z1K+HnnZdx7FYEAODM3ZfoMH8/RrWqh4CmdtDSlJ8t+k28FI/exAEA6lcpizIcRUtEREREREREREQk4hp8VOKVMzUQH7+N/fw6fPdeRGH/1ecAgDJGuujbxLZIYyN68jY22+SeloYEeye2RTc3m0KvPRfg1FJ8HHT1WL6PvxB2V3zcqJJ9vo+vYGaIpQO8sDigCcqZZCTcE6VpmLfvKr5YfAg3wiLljrnyIl583NyBo/eIiIiIiIhKOkNDQ6Rzjk4iIqI8Y4KvGLRs2RImJibKDqPUsjLJMoIv9vMj+BYfuiE+HuLjAEPd/E2HSJRf1S1N5NYYkEiAmlam0NRQzI9o14q2qF02YwTx5RcPcOvNszwfmy6kIyQiI8FnpmeI2paVcjkiZ771KmPfN+3Qp3EtZM7yeedFNHouOYKZuy7jQ9LHKXSvRHwQH3tz/T0iIiIiIqIST0dHBwITfERERHnGBF8xYIJPufI6Ree15+9w/HaEeEzPRrWKPDaikb51IQBiwksiAQQhY7uiSCQS9JMZxXc0z8fefxeBqMSM0XRuleygISncrw0jPW1M6dwQm0b5wra8KQAgXRCw4ex9tJ+/H8duhiM+SYo7bxMAABXNDVHLyrRQbRIREREREZHqi42NhUa6sqMgIiJSH0zwUYlnlccpOhcf/Dh6b0SLutDVLty0iER50apeZSwKaIJa5UygrSFBrXImWBzQBL71Kiu0na4OjWGgrQsA2H47GHHJCXk67kLW9fcKMD1nTupXKYutX7fG+Lb1offfe+1VTAJGrT8D33kHkfbfH3U2ViaQSPgVTiIiIiIiopIuLS1NboYbIiIiyhkTfFTilcsyRefrHKbovPjoDc49eAUAqGxhBH+3GsUSGxGQkeTbNLI51n5RC5tGNld4cg8AjHUN4O/QGACQIE3GttvBeTruQvjH9fc8KisuwQcA2poaGNLcAbsntEVj2/Li9pTUj1/ZPH33JQ7fCFNou0RERERERERERETqjgk+KvHKGOlBSyPjO2Bv4+RH8AmCgEUHr4nPv2pVF9qafGtQyROQZZrODVePQhCEz5YXBAEXwjISfEY6enAoV6VI4qpcxgh/fOmNCmYGcvskEuC3IzeLpF0iIiIiIiIiIiIidcUsBpV4GhoSWP43iu9NNiP4ztx7idCn7wAANuVM0N65arHGR1Rc6pSrigbWGWtL3n0Xjn8j7n+2/OOoV3ibEAMAcKtoBy2Nopu2ViKRIDJe/v0pCMCTt7FF1i4RERERERGpBiMjI6Rxjk4iIqI8Y4KPSoXMdfiiE1IgTfs4/V/G6L3r4vPRfvWgqcG3BZVcAU4txMdBV49+tqzM+nsKnp4zO9UtTeTWW5BIgBqWJkXeNhERERERESmXtrY2uAgfERFR3jGTQaWClenHdfiiEtPEx0duhuN2RBQAwL6iOXzrKn7tMyJV0t7OHeb6RgCAffcvIjIh59FxmdNzAoB7pdpFHttI37oQkJHUw3//C0LGdiIiIiIiIirZoqOjoZmeezkiIiLKwAQflQrlTLIm+FIBAGnp6Vh86OPovbF+jtDQ4FfFqGTT09JBj7rNAAApaanYfONUtuUEQcD58IwRfPraunAsX73IY2tVrzIWBTRBrXIm0NaQoFY5EywOaALfeky8ExERERERlXS5rRNPREREsrSUHQBRccicohP4mODbd+UZHr3OGL3kXLUsvGpXUEpsRMWtb30fLP93HwBg47VjGOHWDhoS2e97hMe9w8u49wCABhVqQkezeH5dtKpXGU1syuDOnTuwt7eHgYFB7gcRERERERERERERlTIcwUelQtYpOt8npEKalo6lh2+K275u4wiJhKP3qHSobl4e3tUcAQDPY97i5JPrcmUuRtwXHxfH+ntERERERERERERElHdM8FGpUM5EdgTfnivPEfY+HgDQqKYV3GyslBUakVIEOLUQHwddPSa3/98XD8THHpWLfv09IiIiIiIiKt1MTEyQxu9eExER5RkTfFQqZB3B9yY+BatO3ROff93GURkhESlVCxtnVDC2AAAce3wFEbHvZPZffJExgk9XUxtOFWyKPT4iIiIiIiIqXTQ0+DElERFRfvA3J5UKWRN8oREf8Do2CQDQ3KEi6lcpq6ywiJRGS0MTfRx9AADpgoCN146L+94lxSEs9i0AwLmCDfS0dJQSIxEREREREZUe0dHR0BSUHQUREZH6YIKPSgU9bS2Y6mckKbLeK47xq6ecgIhUQG9Hb2hpaAIANl0/iZS0VADArehwsQzX3yMiIiIiIiIiIiJSPUzwUalhoKsl89ypalnUtjZXUjREymdlZA6/mg0AAG8TYnDwwSUAwM0sCT73Slx/j4iIiIiIiIiIiEjVMMFHpcLhG2F4GZ0gs+3qs3c4fCNMSRERqYYAp5bi46CrRwF8TPBpaWiioXVNpcRFRERERERERERERDljgo9Khd+O3JTbJpFkv52oNGlcxQE2FhUAAOfD7iAk4h4iEqIAAPXL14CBjp4ywyMiIiIiIqJSwszMDGkSZUdBRESkPpjgo1LhydtYuW2CkP12otJEIpGgX/0W4vP/HV8vPm7E6TmJiIiIiIiomKSnpys7BCIiIrXCBB+VCtUtTfDpl8AkEqCGpYlS4iFSJd3rekFPSwcA8Dz2rbi9UWUm+IiIiIiIiKh4xMbGQlNQdhRERETqgwk+KhVG+taFgIykHv77XxAythOVdmZ6huhU20Nue1RivBKiISIiIiIiIiIiIqLcMMFHpUKrepWxKKAJapUzgbaGBLXKmWBxQBP41qus7NCIVELmOnxZjdn/O/bf/1cJ0RARERERERERERHR52gpOwCi4tKqXmU0sSmDO3fuwN7eHgYGBsoOiUhl7LgTLLdNAgkWnNuOtrauSoiIiEj9aZW1KRVtEhERESmCRCKBjUV5pKnAcIRaZayVHQIREVGumOAjIiI8fv9KbpsAAY/ev1RCNEREJYN5twVKaVdIT4NEQ1MpbRMREREVlJmZGZY0Ha3sMERp6enQ1FCBbCMREVEO+FuKiIhQw6I8JJDIbJNAku3UnURElLuUlBQkJiYqpW0m94iIiEgdJSYm4sOHD8oOQ8TkHhERqTr+piIiIoz37AoBgpjkk0ACAQLGe/orOTIiIvUlCIKyQyAiIiJSG0lJSUhJSVF2GERERGqDCT4iIkJbW1f80elr2JWpCG0NTdiVqYhVnb5GG66/R0RERERERERERKRyuAYfEREByEjyeVeqgzt37sDe3h4GBgbKDomIiIiIiIiIiIiIssERfERERERERERERKRUGhoakEgkuRckIiIiAEzwERERERERERERkZLp6+tDR0dH2WEQERGpDSb4iIiIiIiIiIiISKlSU1ORlpam7DCIiIjUBhN8REREREREREREpFTJyclITU1VdhhERERqgwk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiJRKU1MTEolE2WEQERGpDSb4iIiIiIiIiIiISKn09PSgo6Oj7DCIiIjUBhN8REREREREREREpFQpKSlITU1VdhhERERqgwk+IiIiIiIiIiIiUiqpVIq0tDRlh0FERKQ2mOAjIiIiIiIiIiIiIiIiUiNM8BERERERERERERERERGpESb4iIiIiIiIiIiISKm0tLSgocGPKomIiPKKvzWJiIiIiIiIiIhIqXR1daGtra3sMIiIiNQGE3xERERERERERESkVMnJyZBKpcoOg4iISG0wwUdERERERERERERKlZqaivT0dGWHQUREpDaY4CMiIiIiIiIiIiIiIiJSIxJBEARlB0GqKzQ0FIIgQEdHp1D1CIIAqVQKbW1tSCQSBUWnnnGoQgyqEocqxKAqcahCDKoShyrEwDiKJoaUlBRIJBK4uLgoMDoi1ZN5/6Tsnx+lmSr87CzNeP6Vj9dA+Xj/RJQ/oaGhSEtLg46ODjQ0Sv54hNL4c7q09bm09RcofX0ubf0F1KfPpen+SUvZAZBqU9QbVSKRFDpJWFLiUIUYVCUOVYhBVeJQhRhUJQ5ViIFxFE0MEolEpW8AiRQl83XO17vyqMLPztKM51/5eA2Uj/dPRPkjkUigqalZKpJ7QOn8OV3a+lza+guUvj6Xtv4C6tPn0nT/xBF8RERERERERERERERERGqkdHwthoiIiIiIiIiIiIiIiKiEYIKPiIiIiIiIiIiIiIiISI0wwUdERERERERERERERESkRpjgIyIiIiIiIiIiIiIiIlIjTPARERERERERERERERERqREm+IiIiIiIiIiIiIiIiIjUCBN8RERERERERERERERERGqECT4iIiIiIiIiIiIiIiIiNcIEHxEREREREREREREREZEaYYKPiIiIiIiIiIiIiIiISI0wwUdERERERERERERERESkRpjgI4Vzd3dXavsODg7o1KmT+C8pKSnHskUVq52dHaZNmyY+f/PmDezt7bFkyZIiaS83O3bsQN26dRETE1Os7araeQCU//rMKrdYijJWZb0mslq6dCnatWuHDh06wN/fH2FhYUqJ48WLFxg6dChatWoFX19fLF68GIIgZFs2NjYWW7ZsUWj7dnZ2WLBggfh8zpw52L59u0LbyAsHBwd07twZbdu2hb+/P/7+++9ij4GIiIiIiIiIiIjyhgk+KnGMjY2xa9cu8Z+enl6xx2BmZoZr164hLS0NAHDo0CHUrFkzX3VkHqsI+/fvR926dXHkyJFibV8R54GKRkFeE4oUGhqKkJAQ7Ny5E3v27MFvv/0GExOTYo9DEASMGjUK7du3x+HDh7F3717cvn0bQUFB2ZYvigSfgYEB9uzZg/j4eIXWm1/GxsbYuXMn9u/fj6VLl2LTpk0K7yuRugsMDER4eHi2+44fP46OHTuiXr168PPzw7Zt22T2h4eHw87ODgcPHpTZHhoaCmdnZwwePBjJyclFFruqy+ncBgcHY8KECWjZsiXs7Ozw008/ZXt8SkoK5syZg8aNG8PJyQkDBw7E48eP5co9evQIAwcOhJOTExo3boy5c+ciJSVFpoyPj49cO5GRkWjbti2aN2+e42tA3WV3DdLS0vDHH3+gT58+cHd3h5ubG/r164dLly7JHc9rUHg5vQ9WrVqFzp07o2HDhnByckKHDh2wceNGuS8kCYKAlStXwtvbG46OjujRoweuXr0qV9/r168xevRoODs7w83NDd99953cfUi/fv0wbNgwmW0JCQno06cP3NzccOvWrcJ3WAV97ud8pps3b8Le3h7Ozs5y+/g+IJJXGu+fCvM7VR37nNM1DgwMhJ2dndy/06dPi2XUsb9Azn3OvM6tW7dG/fr10aJFC8yZMwcfPnwQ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REREpEY0NDTw+++/Y/Hixdi/fz+2b9+OihUrYtKkSRg0aJBM2cDAQPzwww9YuHAhkpKS0KVLF9SvXx/fffcdNDQ0sGfPHiQnJ8PFxQVr167Fl19+WaCYJk2ahIMHD+LUqVPYsmULpFIprK2t0bt3b4wYMQImJiYAMkbyLV68GAsXLsScOXNQtmxZ9OrVCxYWFvjf//6Xa7+XLVuGdevWYdeuXThy5Aj09fVRqVIl9OvXT0zI+fj4ICIiAtu2bUNUVBTMzc3h5uaG0aNHw9jY+LNtNG/eHObm5jhw4ABGjhwpbh86dCj+/vtv/PLLL3jz5g0EQUD58uUREBCAr776SqaOuLg4nD17FlOnTi3IqSQiIqIioIr3T8XZp7xydHTE2LFjsXnzZpw5cwbp6ek4duxYjgm+smXLwsvLCwcOHJBJ8LVt2xZRUVFYu3YtXr16hcTERKxevRru7u6YMGGCXH0HDx6Er6+vzFSjRJQ7iVDYFdSJiIiIiIiISohly5Zh+/btOHz4cLZTcW3fvh0REREYPXp0tsevW7cOq1atwtGjR+WmnyIiIiIqaS5duoR+/frhwIEDqFatmtz+8PBwTJ48GRs2bMj2+Dt37qBLly7YsWOHOK06EeUN1+AjIiIiIiIi+s+AAQOQkJCAffv25ftYqVSKdevWYcSIEUzuERERUanQsGFDNG7cGKtWrSrQ8StXroSfnx+Te0QFwBF8RERERERERHl0584dxMbGwt3dXdmhEBEREam82NhYHD16VFyTmYgUhwk+IiIiIiIiIiIiIiIiIjXCKTqJiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4hUVmBgIOzs7GBnZ4eQkBBlh0MlXEhIiPh6CwwMVHY4RERERERERERERDnSUnYARKXdu3fvsH79epw6dQphYWFIS0uDpaUlXF1dERAQAAcHB2WHKGPdunWIi4sDAIwePVrJ0RRMSEgIAgICZLZJJBIYGhrCxsYGHTt2RK9evaCpqamkCNVTYGAgduzYkaeyo0aNUtvXDxEREREREREREZGyMcFHpET//vsvRo0ahejoaJnt4eHhCA8Px65duzBp0iQMHDhQOQFmIygoCBEREQDUN8GXHUEQEB8fj2vXruHatWsICwvD5MmTlR0WEREREREREREREZEcJviIlOTVq1f46quvEBMTAwBo2LAhAgICYGBggAMHDmDbtm1IT0/H7NmzUa1aNTRv3lxpsaanp0MqlUJXV7dY2ktISICBgUGxtGVpaYmFCxciKSkJW7duxYEDBwAAmzdvxoQJE6Cjo1MscZQEw4cPR7du3cTnK1aswOnTpwEA/v7+6Nq1q7jP2to62zqK89oTERERERERERERqSuuwUekJKtWrRKTe9WrV8fatWvh5+eHpk2bYubMmfD39xfL/vrrr+LjJUuWiOuEbd++Xdye0/ph//77L8aMGYNWrVqhYcOGqFu3Lpo0aYKxY8fi7t27MjFlrXvr1q347bff0Lx5c9SpUwf79u2DnZ2dOHoPgFjWzs5O3CYIArZt24aePXvCxcUFjo6O6NixI9avX4/09HSZ9nx8fMTjX7x4gdGjR6NBgwZo3759tucsPj4eTk5OsLOzg4+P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BEFpbaekpCil/dLatrLbZ9u85my7ZLevzN8pREREREREREREJQlH8NFnZY7cq1evXrG3nZCQgDt37qBmzZowMDBg26WgfbbNa862S3b7N27cKLa2iIiIiIiIiIiISjKO4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RERERERERERERERGRGmGCj4iIiIiIiIiIiIiIiEiNMMFHREREREREREREREREpEaY4CMiIiIiIiIiIiIiIiJSI0zwEREREREREREREREREakRJviIiIiIiIiIiIiIiIiI1AgTfERERERERERERERERERqhAk+IiIiIiIiIiIiIiIiIjXCBB8RUSknkUigr68PiUSi7FCIiIiIiIiIiIiIKA+0lB0AEREpVlp6OjQ18v79DX19fTg4OBRpG0RERERERERERESkOEzwERGVMJoaGvjhr9N4+iamSOqvVs4UP/X2KpK6iYiIiIiIiIiIiCh3TPAREZVAT9/E4F7Ee2WHQURERERERERERERFgPOrERERlTJcd5GIiIiIiIiIiEi9cQQfERGRmktLS4emZhGvu5jPNoiIiIiIiIiIiKjoMMFHRESk5jQ1NfD9z3Px5NnzIqm/etUqmP7dpCKpm4hInS1ZsgRLly4FAMyaNQv+/v5Kjih3Pj4+iIiIAADcu3dPydHkX2BgIHbs2AEACAoKgru7u5IjKl7h4eFo0aIFAMDNzQ0bNmxQckRERKTuVOF+Rt3vT4iIlIUJPiIiov+zd9/RUVV7G8e/k94TeofQpTdFauhFEQVFUURFsXC9oNcOtquvBRBR6kWKBRBBAakqoID0HiD0FkIgIaT3NpOZ94/ISAwlQJKT8nzWYpE5s+fs5wyjc3J+Z+9dApw9F8qJU2eMjiEiUiRFREQwbdo0tm/fTmRkJK6urpQtW5a6devStGlTRo4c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3LhA+xAREREREREREZGSSwU+ERGRfODo4MB7E7/i7PnwAtl/7RpV+ei1EQWybxERERERERERESleVOATERHJJ2fPh3Mi+JzRMURERERERERERKSE0zxfIiIiIiIiIiIiIiIiIsWICnwiIiIiIiIiIiIiIiIixYgKfCIiIiIiIiIiIiIiIiLFiAp8IiIiIiIiIiIiIiIiIsWICnyFYPTo0Vy4cOGqz2VkZDB58mS6d+9O06ZN6dq1K+PHj8/RxmazMWvWLLp27Urz5s0ZPHgwBw4cyNHm559/pmHDhsTGxubYPm/ePBo2bMiUKVPy9ZhERERERERERERERETEGE5GByjNrFYrL774IufPn2fkyJFUr16d8PBwzp49m6Pd7NmzmTJlCq+//joNGzZkwYIFPPPMM6xYsYIaNWpcc/8LFizgk08+YcSIEbz00ksFfTgiIiIiIiIiIiIiIiJSCDSCr4BYLBYmTpxIQEAAy5cvp2/fvvTu3ZuZM2fa2yxdupSDBw/y/fff8+CDD9K2bVsGDBjAK6+8Ym+TkZHBzJkzeeaZZxg2bBjt27fniy++wM/Pj6+//vqa/f/000989NFHPPfcczn2JyIiIiIiJd+SJUto2LAhISEhObbPnz//qjN8xMfHc8cddzB79ux86f+7775j06ZN+bIvERERERERyU0j+ArIvHnzmDNnDq+88gr79u3jvvvuIzExkfDwcHubxYsX07dvXypWrHjN/QQGBpKcnMw999xj3+bi4kKvXr34/fffr/qapUuX8v777/P000/z+uuv599BiYiIiIhIsdC6dWsA9u/fj7+/v317YGAg7u7u7N+/P0f7/fv3Y7PZaNOmTb70P2/ePLp27UqXLl3yZX8iIiIiIiKSkwp8BWT37t20bt2a559/ntGjR9OqVSuqV69uf95sNnP06FG6du3Km2++ybp16zCZTAQEBPDuu+9SoUIFAIKDgwGoU6dOjv3XrVuXuXPnkp6ejpubm337ypUrGT9+PE8++SRvvfVWvhyLzWYjNTU1X/Z1M9LS0nL8fTtMJhPu7u63vZ+8SEtLw2az3dbrr/z7dhSn4768jyv/LkwlpW8j/81L8+dN73ve2Gw2TCZTPiYSEZFrqVOnDmXLliUwMJCBAwfat19+vHz5crKysnB0dLRvd3V1pWnTpkZFFhERERERkZugAl8BqVixIocPHyYyMvKqz8fHx2M2m5k9ezZ33XUX06ZNIzY2lgkTJjBq1CgWLVoEQGJiIi4uLri6uuZ4vY+PDzabjYSEhBwFvrFjx9KhQwfefvvtfDsWs9nMsWPH8m1/N+uf0wrdCnd3dxo3bnz7YfLg7Nmz+VIwKK3HDflz7KW1byP/zYvC583Z2Rknp7x/tbm7u3Pp0qWb6ttisWA2m3PtpzS/7zfDxcUln9KIiMiNtG7dmsDAQPvj8PBwIiIiePLJJ/npp584ceKE/TskMDCQpk2b4uLiQkREBJ9//jlbtmwhLS2NZs2aMWbMmBzFv/Xr1zN9+nTOnj2Lo6MjNWvW5OWXX6ZLly50796dsLAwFixYwIIFC4Ds31MefPDBwn0DRERERERESjAV+ArIiBEj2L17Nz179sTNzQ03Nzd69+5Nhw4dALBarQB4enoybdo0+wXP8uXL8/TTT7Njxw7at29/0/126tSJ7du3s3btWvr06ZMvx+Ls7Ey9evXyZV83Iy0tjZCQEPz9/W97dEphjhipXbv2bY/gK43HDfl77KW1byP/zY3+vJlMJlxcXHF0LNjlZbOyrGRmZhSZYzf6fb8Zp0+fzsc0IiJyI61bt2b9+vUkJCTg6+tLYGAgVapUoXbt2jRs2JDAwEAaN26M2Wzm0KFDPPXUUyQkJDBkyBA8PDx477338Pb2Zv78+Tz11FOsW7eOcuXKERoayssvv0y/fv147bXXsFqtHD9+nISEBACmTZvG888/T+vWrXnmmWcAqFmzppFvhYiIiIiISImjAl8BqVq1KqtWrWLHjh1MmjSJoKAgFi1aRNeuXZk+fTo+Pj6YTCZat26dYzRD27ZtcXR05PTp07Rv3x4fHx8yMzPJyMjIMYovMTERk8mEr69vjn7Hjh3LmDFjeO211/Dx8bmlIuE/mUwmPDw8bns/t8rd3d3Q/m9WfhWHSutxX96XUcdeWvu+FYVdCM1r3+9N/4GQ8KuPnr5d/lUr8tG/hxTZYy/qfWt6ThGRwtWmTRtsNhsHDhygS5cu7N+/n1atWgHZxb/9+/czdOhQjh49SkZGBm3atGHu3LkkJiayePFiypUrB0D79u3p06cPX3/9NW+++SZHjx7FbDbz3nvv4eXlBUDnzp3t/TZu3BgXFxfKly9Py5YtC/24RURERERESgMV+AqQs7MzAQEB/Prrr4wcOZJTp04xYsQINm7cSM+ePalWrdo1X5uRkQH8vfbe2bNnueOOO+zPBwcHU7Vq1RzTcwI4OTkxdepUnn76aV588UXmzp1L8+bNC+DoRESKppDwSE6EhBkdQ0RExHBNmjTBzc2NwMBAunTpkmM9vpYtWzJx4kQge3pOk8lEq1atmDFjBnfffTe+vr5YLBYAHBwcuOuuuzh06BAADRs2xNHRkddff51HHnmEu+66C29vb2MOUkREREREpJQq2HnMSrGrTWHWpk0bAOLi4gDo1q0bgYGB9mIewM6dO8nKyqJJkyZA9p21Xl5e/Pbbb/Y2ZrOZdevWERAQcNW+PTw8mDVrFtWqVeP555/nzJkz+XZcIiIiIiJSPDg7O9OsWTMCAwNJSUnhxIkT9hF8rVq1sq/JFxgYSL169fD19SUuLo4//viDJk2a5PizYsUKIiIigOwpm7/66iuSkpIYOXIk7du3Z8SIEYSHhxt5uCIiIiIiIqWKRvAVkNdee41GjRpx1113kZqayvHjx1m+fDmurq60bdsWgOHDh7NixQpefPFFnnzySWJjY5k4cSJt2rShXbt2ALi6uvLCCy8wdepUypYtS4MGDVi4cCHx8fEMHz78mv37+vry9ddf89hjjzF8+HAWLlxIlSpVCuXYRURERESkaLg87ea+fftwcXGhUaNGAFSrVo0KFSoQGBjI/v376d69O5D9e0Tnzp15+eWXc+3ryqUFAgICCAgIIDk5mc2bN9uXCpg7d27hHJiIiIiIiEgppwJfAbnnnntYtGgR3333HTExMWzZsoX69evzv//9j1q1agFQpUoV5s2bx6effsqoUaNwd3enR48ejB49Osc6Rc899xw2m41vvvmG2NhYGjVqxNdff02NGjWum6FSpUp88803DBkyhKeffpoffviBsmXLFuhxi4iIiIhI0dG6dWu++uorFixYQLNmzXBycsrx3IoVK4iKiqJ169YAdOjQgZUrV1K3bt08rQ3s5eXFvffeS1BQEKtXr7Zvd3Z2zjFTiYiIiIiIiOQvFfgKSK9evejVqxcAo0ePZuTIkVSvXj1Xu0aNGjF//vzr7stkMvHCCy/wwgsvXLPNgw8+yIMPPphru7+/P9u3b7/J9CIiIiIiUhK0atUKBwcHNm3axPPPP5/juZYtW/LZZ58Bfy8nMGzYMFatWsXQoUN58sknqVq1KrGxsRw8eJBKlSoxbNgwFi1axIEDB+jcuTMVKlTgwoULrFy5ko4dO9r3XadOHXbu3Mm2bdvw8fGhevXqlClTpvAOXEREREREpIRTgU9ERERERKSE8vHxoV69epw8edK+/t5lrVq1wmazUbFiRfvsIGXKlOHHH39k0qRJfP7558THx1OuXDlatGhhv4GxYcOGbNy4kbFjxxIfH0+FChXo169fjmk9X331VT744ANGjRpFSkoKY8eOveoNiSIiIiIiInJrVOArBD179sTHx8foGCIiIiIiUgqtWrXqqttbtWrFiRMncm2vUKECn3zyyTX316pVK2bOnHndPuvXr8+CBQtuLqiIiIiIiIjkmQp8haBnz55GRxAREREREREREREREZESwsHoACIiIiIiIiIiIiIiIiKSdyrwiYiIiIiIiIiIiIiIiBQjKvCJiIiIiIiIiIiIiIiIFCMq8ImIiIiIiIiIiIiIiIgUIyrwiYiIiIiIiIiIiIiIiBQjKvCJiIiIiIiIiIiIiIiIFCMq8ImIiIiIiIiIiIiIiIgUIyrwiYiIiIiIiIiIiIiIiBQjKvCJiIiIiIiIiIiIiIiIFCMq8ImIiIiIiIiIiIiIiIgUIyrwiYiIiIiIiIiIiIiIiBQjTkYHEBERERERkeLNZrWRnpxJWkIm6YnZf9KSMjGnW8jKtGLJyCLLbCXLYsWaZcWWZcNqtWECHJ0dcXRxwMnFEUdnBxxdHHH667GTiyOu3s54+Lni7pv9x8HRZPThioiIiNy2LKuVpDQziemZJKZmkphmJiEtk6S0TBLTMknNtGDJsmGz2ciy2XijX0tMJhNpCRns+fEkJgcTJgcTDg4mnN0dcfN2wc3LBVdvZ1y9XHDzcsbV2xk3LxejD1VECogKfCIiIiIiInJNWRYriZdSSYxIIeHiX39HpJAcnUZaQiZpiZlkJGdisxZCGBO4ebngUcYVd18X3H1d8Srnhm8VT3yreuFX1RPfKp44uTgWQhgRERGRqzNnWQmPSyEsNoXzsclciEnmQmwyF2JTiE1OJzHdTEqGGZst7/t8vV9LTEB6spl9i0/l+XUmB3DxdMbN2wV3Hxd8Knrg+9c5k28VT3wre+Jd0UM3UYkUQyrwiYiIiIiICOnJmUQHJxB1JoHos4nEhSWTeDGF5Ji0wine5YUN0pMySU/KvHYbE3iVc8e3qid+VT3xq+pFeX8fKtb3w6u8e+FlFRERkRIvKimNoxdiOR4ez/mYZHsx71JiGlnWm6jeFSCbFTKSzGQkmUkITyHieFyuNg5OJrwreuBbxRO/vwp/ZWv5UKmBH55l3AxILSJ5oQKfFFkmkwl3d3dMJt09IiIiIiKSn+LDkok6k0BU8F9/zsSTFJlmdKz8YYPk6DSSo9MIC4rO8ZS7nysV6/lSsa4fFer5UbG+H2WqeRkUVERERIqTSwmpHLkQy5GwOI7+9XdUYsk4f7JabCSEp5AQnkLoP57zKu9Oxfp+VGpQhkoNsv/28HM1JKeI5KQCnxQaq82Gw00U69zd3WncuHGB9iEiIiIiUtJZs2xEnYkn7FA0YYdjCDscQ1p8htGxDJEWn8G5vZGc2xtp3+bi4USlhmWo3rw81ZuXp/IdZTXFp4iISCmXbraw72wU+85GceRCLEfD4ohOSjc6liEu3zgVvOOifZt3Rfe/Cn5lqNywDFWblMPJVedPIoVNBT4pNA4mExtORhOfZi6Q/fu5O9O9QfkC2beIiIiISHGRZbZy8VgsYYejCTsUzcWjsWSmWoyOVWRlplo4vz+K8/ujAHB0caDKHWWp3qIC1ZuXp0pjFfxERERKOqvVxpGwWHacusT2kxHsPxdFpqWozFFe9CRFppEUmcbpreEAODo7UK1pOWq1qUTNOytSsa6fsQFFSgkV+KRQxaeZiUm5znoZIiIiIiJy01Li0jm7K4KzuyI4ty8Sc5oKercqK9PKhaBoLvw1vaejswNVGpelTrsq1G1fBT9N6SkiIlIinItOYsepCLafimD36UgS0nTN8lZlma2E7o8idH8UzAEPP1dqtq5IzTYVqdWmIl7ltA6ySEFQgU9ERERERKQYunQyjrO7IgjeFcGlk3FgMzpRyZRltnLhYDQXDkazeeYhytb0pk777GJflUZlMTloiQAREZHiIjAkit8OhLLxaBhhcSlGxymxUuMzOL7hPMc3nAegnL8PtdpUpF7HqlRrphnYRPKLCnwiIiIiIiLFRPiRGI5vOM/pbeGkxJTOdWCMFhuaRGxoEnt/PImHnyu1765M3Y5V8b+zEo7ODkbHExERkX84cC6aNQdDWRt0noiEVKPjlEoxIYnEhCQSuPQ03hXcadClOg27VadSgzJGRxMp1lTgExERERERKcJiziXa74BOjNBFqaIkNT6DI2vPcWTtOdy8XWjQpRqNetWkauNyRkcTEREp1YJCY1gTFMrag6GEx+v8qShJikpj35JT7FtyCr9qXjTsml3sK1fLx+hoIsWOCnwiIiIiIiJFTFJUGic2Zhf1os4kGB1H8iA9KZOg1WcJWn0Wv2qeNOpRk0Y9a+JbxdPoaCIiIqXC2chEft4TzG8HQzX9ZjERH5bMrgXH2bXgOOX8fbijew0adq2u8yeRPFKBT0REREREpAiwZtkI3nGRg6uDOb8/EpvV6ERyq+LDUtgx7xg75h2japNyNO5Vk4bda+Dirl/BRURE8pMly8r6IxdYtOM0O09fMjqO3IaYkES2fXOEbd8coXqL8rR8oC51O1TFwVHrHYtci367EBEBTCYT7u7umEw6aRAREZHClRqXzqHfQji0+ixJUWlGx5F8Fn4khvAjMWyedYhGvWrSon8dTUElIiJymyLiU1m86zSLdwcTlajzp5LmwsFoLhyMxruCO83uq02ze/zxKONmdCyRIkcFPhEpsbKsNhwd8lawc3d3p3HjxgXah4iIiMiVwg5Hc3BlMKe3hpNl1nC9ki4z1cLBFcEcXBFM9RblaTWgHnU7VMGkc0kREZE823byIot2nGbj0TCyrDaj40gBS4pKY/u3R9n1/XHqB1Sj5QN1qdKorNGxRIoMFfhEpMRydDDxyS8nOBdbMIsp1yrrwTv9GhbIvkVERKRkyjJbObY+lP3LzhAdrLX1SqvLd6X7Vvag5YC6NOnrj6uns9GxREREiqTUTAuLd55m4Y5TnItONjqOGCDLbOX4+vMcX3+eSg38aHF/XRp2q46Ti6PR0UQMpQKfiJRo52JTORWphZVFRETEWJlpFg79cpbApadJjtY0UpItISKVTV8dYse8Y7QcUJfWD9XD3cfV6FgiIiJFQkq6mQXbT/Hd5uPEpWQYHUeKiEsn41n3+T62zD5E64fq03JAXa1zLKWWPvkiIiIiIiIFJD05kwPLzrB/2RnSkzKNjiNFVGaqhd0/nGD/sjO0uL8ObR6qp3VmRESk1EpMy+T7rSeZt+UECWk6f5KrS0vIZNs3R9i35BRtBqnQJ6WTPvEiIiIiIiL5LD0xk31LT3Fg+RkyUy1Gx5FiwpxmYe+PJzmw4gzN+9Xmzocb4FlOhT4RESkd4lMymLvlBAu2nSQp3Wx0HCkm0hOzC32BS7MLfS0eUKFPSg990kVERERERPKJOc3C3sWnCFx6SoU9uWWW9CwCl57m4Kpgmt3jz12PNcSrnLvRsURERApETHI63246zsIdp0jN0PmT3Jq0hEy2fv3XiL6H69Py/ro4q9AnJZw+4SIiIiIiIrfJmmXl8G8h7Jx/nJTYdKPjSAmRlWnlwIpgDq89R5tB9bnrkQa6UCUiIiVGSoaZORuPMXfzcdLMWUbHkRIiLSGTrXOOsG+xCn1S8umTLSIiIiIichtObwtn2zdHiA1NMjqKlFCW9Cx2fX+cw7+G0H5YY5r2qYXJwWR0LBERkVuSZbWydHcwU9cdIjpJN0ZJwbhc6Nu/7Awdn2lCk961jI4kku9U4BMREREREbkFF4/FsmXWIcIOxxgdRUqJlNh0/vgikAPLThPwQjNqtalkdCQREZGbsu3kRcav3M+pSwlGR5FSIiUmnXUT9nFwxRm6/Ks51ZqWNzqSSL5RgU9EREREROQmpMSks2lmECc2XjA6ipRS0WcT+Xn0NvzvqkTA880o5+9jdCQREZHrCo1JYtzK/Ww8GmZ0FCmlLp2M56dXNtOgSzUCnm+Gd0UPoyOJ3DYV+ERERERERPLAZrVxYGUw2789Qmaqxeg4IoTsuURoYCStH6pHuyca4eymX/FFRKRoSc20MHP9Eb7bfJxMi9XoOCKc3BTG2V0R3P34HbQeVB9HJwejI4ncMp39i4iIiIiI3MClU/Gsn7SfSyfjjI4ikoM1y8ben05xanMY3V9uhf+dmrZTRESKhg1HLvDRsn1EJKQaHUUkB3N6Flu/PsLR30PpNrIFNVtVNDqSyC1RgU9EREREROQaMlLMbP/uKAdXBmOz2oyOI3JNCRGpLBuzjYbdqtP1X83xKONmdCQRESml4lMy+Hj5Pn45cM7oKCLXFRuaxNI3t9KwW3W6jWyBu4+r0ZFEbooKfCIiIiIiIldxaksYG6cfJCUm3egoInl2YuMFQvZeovNzzWh2j7/RcUREpJT5/dB5/m/ZXqKTdP4kxceJjRc4fyCKXq+0pk77KkbHEckzFfhEpMgwmUy4u7tjMpmMjiIiIiKlWHpyJhumHODExgtGRxG5JRlJZv74IpBjf4TS5/U2+FbxNDqSiIiUcHEpGXy0bC+/HQw1OorILUmNy2DF+zto3KcWXf/VHFdPZ6MjidyQVpAUkQJjvclprNzd3WncuDHu7u4F1oeIiIjI9YQGRjL/+fUq7kmJEBYUzfcj1nNknaZIExGRgrPmYCj3TfhFxT0pEY6uPcf85/8gdH+k0VFEbkgj+ESkwDg4mJi0/gwX4tMKZP/V/dz5T4+6BbJvERERKV0smVlsnXOY/cvPgO4fkhIkM9XCugn7OLsrgp4vt8LNx8XoSCIiUkLEJKfz0bK9rA06b3QUkXyVFJnG0re20vL+OnR6tinObiqjSNGkT6aIFKgL8WmcjU41OoaIiIjINV06Fc+acXuIDU0yOopIgTm1OYyLR2Pp82YbaraqaHQcEREp5radvMibP+wgNiXD6CgiBcMGB1YEE7I3kj5vtqFq43JGJxLJRVN0ioiIiIhIqbV74QkWvbRRxT0pFZKjs+9G3zQzCEtmltFxRESkGLJabUxdG8TzczapuCelQnxYMj+9solt3x7BpqWCpIjRCD4RERERESl10hMz+W38HkJ2XzI6ikjhskHgktOEBkZx3/t3U6aal9GJRESkmIhJTueNH7az45TOn6R0sVlh9w8niDgRx71j7sLd19XoSCKARvCJiIiIiEgpc+lUPAv+vUHFPSnVooMTWPjvjQTvuGh0FBERKQb2Bkfy4JdrVNyTUi10XyQLXtzApZNxRkcRAVTgExERERGRUuTQbyH8+PKfJEZojWCRjBQzK/67g+1zj2rKKRERuaY5G48ybOYGIhPTjI4iYrikyDR+/M8mDv0WYnQUEU3RKSIiIiIiJZ8lM4sNUw9wZM05o6OIFC022PX9cSJPxtN39J24ebsYnUhERIqIhNRMxvy4k41Hw4yOIlKkZJmt/PFFIBHHYuk2sgVOLo5GR5JSSiP4RERERESkREuISOHH/2xScU/kOs7ujuCHkRuJCk4wOoqIiBQBx8PjeGjSGhX3RK7j8G8h/PTKZhIjNTuIGEMFPhERERERKbEuHotl4ag/iTwVb3QUkSIvITyFRS//yYmN542OIiIiBtpy4iJD//cHYXEpRkcRKfIunYzjhxc3EBoYaXQUKYVU4BMRERERkRLp1OYwFr++mbT4DKOjiBQblvQsfv10D7sXnjA6ioiIGGDxrtO8+M0mUjIsRkcRKTbSEjL5ecw2glafNTqKlDJag09ExGAmkwl3d3dMJpPRUUREREqMvT+dZMucw2AzOolI8bTtmyMkXkql+6iWODjqPFVEpDSY+OsB5mw8ZnQMkWLJZrWxfvJ+UmLSaP9UY6PjSCmhAp+ISAHIstpwdMjbhRB3d3caN775L/6b6UNERKS0sGbZ2DjtgO6eFckHh345S3J0Gv3eaYuzuy4fiIiUVJmWLMb8uItfD2i9YpHbtfP746TEptP9pVa6SUoKnM7QRUQKgKODif/+fJCQ6OQC2b9/eS8+fLBFgexbRESkuMpMs/DLx7sI2X3J6CgiJcbZXREsfn0LD3zcHs8ybkbHERGRfBafmsHI77aw72yU0VFESoxDv4aQEpdBv3fa4uTqaHQcKcFU4BMRKSAh0cmciEg0OoaIiEipkBKXzrIx24g6k2B0FJES59LJOH586U8GfNqRsjW8jY4jIiL5JDQmiRe+3kRIVJLRUURKnOAdF1ny5hYe+Kg97j6uRseREsrB6AAiIiIiIiK3Izk6jcWvbVZxT6QAJUSk8uPLm4g4EWd0FBERyQfHwuN4bOrvKu6JFKCLR2P56ZXNJF5KNTqKlFAq8ImIiIiISLGVEJHCT69uJu58wUyLLSJ/S0/KZOmbWwg/GmN0FBERuQ1HL8TyzMwNxKZkGB1FpMSLDU1i0ct/EhWsmxEl/6nAJyIiIiIixVJcWDKLX91MwsUUo6OIlBqZqRaWjdlG2KFoo6OIiMgtOHw+hmdmbSQ+NdPoKCKlRkpMOotf3cylk5oJQfKXCnyFYPTo0Vy4cOGq2xs2bJjrz+bNm3O0y8zMZPz48XTs2JGWLVvy9NNPExwcnKPN1KlTadWqVa4+xo0bxx133MHixYvz96BERERERAwUE5LI4lc3kxSVZnQUkVInM9XCsre3cf5AlNFRRETkJgSFxjB89kYS0lTcEylsGSlmlo7eSuSZeKOjSAmiAp/BatSowY8//pjjzz8LdR9//DGLFy/mlVdeYerUqWRmZjJs2DCSkq4/R/aECRP47rvv+PDDD3n44YcL8jBERERERApN5Ol4Fr++mZTYdKOjiJRa5vQslr+7nXP7LhkdRURE8uBgaDTPzt5IYprZ6CgipVZGkpmf39pK9FlN1yn5QwW+AmKxWJg4cSIBAQEsX76cvn370rt3b2bOnJmjnZubGy1btszxx9vb2/58REQES5Ys4Y033mDQoEF07tyZ6dOnk5SUxKJFi67Z/5dffsmcOXN4//33GTx4cIEdp4iIiIhIYbp0Kp4lb2whLUF3nosYzZKRxYr3d3B2d4TRUURE5DoOnIvm2dl/kpSu4p6I0dISMln65lZiQhONjiIlgAp8BWTevHnMmTOHoUOH0qVLF8aOHctTTz1FYuLN/Ye7detWrFYrffv2tW/z8/OjY8eOuabyvGzq1Kl89dVXvPfeewwZMuS2jkNEREREpKiIPZ/Esre3kZGsi1MiRUVWppVVH+wkZI9G8omIFEWBIVE8O3sjySruiRQZqfEZLH1zK3FhyUZHkWLOyegAJdXu3btp3bo1zz//PKNHj6ZVq1ZUr149V7tz587Rpk0bMjIyaNCgAS+++CI9e/a0Px8cHEy5cuXw9fXN8bq6deuyZMmSXPubMWMG06ZNY8yYMQwdOjRfjsVms5Gamnpb+zCZTLi7u+dLnhtJS0vDZrMVqf5v9vVX/n07jDxuo9/z0nrspbVvo/svrX3fLJvNhslkysdEIlKaJEam8vNbW0mLzzA6ioj8Q5bZyqr/28mDYztSrWl5o+OIiMhf9odE8dycP0nNsBgdRUT+ISUmnSVvbOGRiQH4VvE0Oo4UUyrwFZCKFSty+PBhIiMjr9mmUaNGNGvWjHr16pGUlMTChQv597//zeTJk+0j9hITE3NM2XmZj48PCQk55+pNTU1l0qRJPPzwwwwbNizfjsVsNnPs2LHb2oe7uzuNGzfOp0TXd/bs2VzFMaP7vxUhISG3vQ8jj9vo97y0Hntp7dvo/ktr37fCxcUln9KISGmSGpfO0je3khR1++dYIlIwLOlZbJoRxJDp3Y2OIiIiwOlLCfzrm80q7okUYclRaSx5YwsPTwzAp5KH0XGkGFKBr4CMGDGC3bt307NnT9zc3HBzc6N379506NDB3uapp57K8Zru3bvz6KOPMmXKlBxTcuaVm5sbzZo1Y/Xq1QwcOJA2bdrc9nEAODs7U69evdvaR2GO2Khdu/ZVR/YY2f/NSEtLIyQkBH9//9selWPkcRv9npfWYy+tfRvdf2nt+2adPn06H9OISGmRkWLm5zHbiNf0NSJFWoW6vjzwcYcbNxQRkQIXmZDKC3P+JCFNaxaLFHWJl1KzR/J9EYBX+cKZoUlKDhX4CkjVqlVZtWoVO3bsYNKkSQQFBbFo0SK6du3K9OnTcXR0zPUaBwcHevfuzYQJE0hPT8fNzQ0fHx+Sk3NfzEhMTMw1baeDgwMzZszgiSeeYMSIEXz//fc0bNjwto/FZDLh4VF87iAorKnqCrp/d3d3ve/FoG+j+1ffpa//4ty3pucUkZtlTrew/J3tRJ1JuHFjETFM9ebluf//2uPq6QxAVkYGluRkXMuVMziZiEjpk5xu5oVvNhEef3vL7YhI4Um4mMLyd7fzyJddcHFXyUbyzsHoACWZs7MzAQEBNGjQgClTpjBjxgw2btzIxo0b87yPOnXqEB0dnWs6zuDgYOrUqZOrvbe3N19//TVlypRh+PDhnD9//raPQ0RERESksFmzrKz+v12EH4kxOoqIXEfdDlUYOLajvbhnSUlmz5D7OfTq81hSNPJWRKQwmbOsvDxvK8fD442OIiI3KepMAr9+shtr1q3PnCSljwp8BeRqU5hdnjIzLi7uqq+xWq2sWbOG+vXr4+bmBkCnTp1wcHBg3bp19nYJCQls3bqVgICAq+6nXLlyfPPNN5hMJp555hmioqJu93BERERERArV+skHCNlzyegYInIdTfrU4r732+Hkkj1DTWZsDLse6kPGxTBSTp3gyOiXsFrMBqcUESk93v1pF9tPRRgdQ0Ru0dldEWz6KsjoGFKMaLxnAXnttddo1KgRd911F6mpqRw/fpzly5fj6upK27ZtCQsLY/To0fTr149atWqRkJDAwoULOXz4MFOnTrXvp3LlygwaNIjPPvsMBwcHKlWqxMyZM/H29ubRRx+9Zv/Vq1fn66+/ZujQoTz77LN8//33eHt7F8ahi4iIiIjclv3LTnP4txCjY5RKkRnnOZESSHhGMEmWONwcPKjoWpO2vr3wc65gb/dV6Jhr7qOaWz36Vxx+3X5OpwRxLu0YlzLPk2iJoYprbR6o9HyudsmWBDbHLuNiRghejr7c7dcXf49GOdoEpx5mc+xyHqv6Oq4Objd5xHKr7nykPp2fa2Z/nBZ2nr2PD8SamW7fFr9vN6cnfkqDt/5rREQRkVJl4q8HWBkYYnQMEblNB5afwa+aF60G1DU6ihQDKvAVkHvuuYdFixbx3XffERMTw5YtW6hfvz7/+9//qFWrFvHx8Xh5eTFjxgxiYmJwdnamadOmzJ49m86dO+fY17vvvounpycTJ04kJSWF1q1b8+23396wYNegQQNmzpzJ008/zQsvvMA333xjHxkoIiIiIlJU1WlfhUO/hhATkmh0lFLnQOJmIjLOUcejKeW8q5CalcThpB0sSZvGg5X+RVmXygB0L/dIrtdGZV7gUNJ2arjVv2E/R5J3Ep0ZRgWX6mRYr71G0MaYxaRkJdLOry8RGef4PfoHBld9FR+nMgBYbGZ2xP1KW7/eKu4Vos7PNeXORxrYHyedOErg8EfBas3V9uKKxXjUqUf1hx8vzIgiIqXKD9tPMmfjMaNjiEg+2TQjCN8qntS5u7LRUaSIU4GvgPTq1YtevXoBMHr0aEaOHEn16tXtz/v5+TFjxow87cvFxYW33nqLt95665ptRo0axahRo3Jtb9WqFQcOHLi58CIiIiIiBvKt7Mmjk7vw6yd7OLtb00wVpuY+nejhMhhH09+/Ktb1aM7ii5PZn7iJHuUHA9DAs1Wu14anBwMm6nm0uGE/Pco9gqejDyaTAz9enHTVNharmbCMYO6v+BxV3WrT2OtuIjLOcSHtJI297wbgYOIWXBzcaOR5580frNw0k4OJnq+0omlff/u22F3bOPTKC9d93Zkpn+FR05+yd3cs4IQiIqXPxqNhfLI80OgYIpKPbFYbv36ym0e+DKBiXT+j40gRpjX4RERERETEcHEpGbz47WbSMi0AuHg4c///tafVg/UMTla6VHatlaO4B+DnXJ4yzhWJM0de83VZNgvBqYep6lobLyffG/bj5eSHyXT9X0ezsAA2XB3cATCZTLg6uGO2Za/plmxJYH/iJjqW6X/Dfcntc3Rx4L7377YX92w2G5fWrLphcQ+ArCyOvvc6qeeCCzakiEgpcy46ibcW7sBqsxkdRUTymTnNwop3d5Ack2Z0FCnC9FtQIejZsyc+Pj5GxxARERERKZIsWVb+M38rG4+G0f2TFUTEZ0/Z6OBoouu/mtPzP61wcDIZnLL0stlspFmTcXP0vGab0LQTZNrSqe/ZMt/6dXVwx8epLPsTN5JoieVkyn6izRep6Jo9M8rO+N+o6daAqm61861PuToXDycGftqReh2rAtmfiQsLv+P4/117LcZ/ykpO4vAbIzEnJhRUTBGRUiUt08LL87aSlG42OoqIFJDk6DRWvLsDc5rF6ChSRKnAVwhU4BMRERERubaxKwPZfSZ7dFh8aiY9xq5gb/Dfo8Wa9avNg2M74ertbFTEUu1U6gFSshKp59H82m1SDuCIE3U8muZr313KPsj59FP8ED6BDTE/0cy7A1Vc/YnIOEdI2lHal7k3X/uT3Dz8XHl4YgA1WlQAsot7wdMmEjxt4k3vK+1CKMfeex3bVdbqExGRm/Phz3s4cTHe6BgiUsAiT8ezfsoBo2NIEaUCn4iIiIiIGGbxrtP8sP1Ujm1WKzwxYz0/bD+J7a8pp2q0rMBjU7tRprqXETFLrThzJFtjV1DJpSYNPFtftU2mNZ1z6cep6d7QPp1mfqnmVpehVd9iYKV/MbTqW3Qscx82m5Vtcato7t0Jb6cyHEnayaLwL1gYPpEjSbvytf/SzqeyB49M6kLFen4A2KxWjn/0NhcWfnfL+4zbs4PQebPzJ6CISCm1aMcpVuwLMTqGiBSSY3+EcmTtOaNjSBGkAp+IiIiIiBhif0gUHy3bd83nP1q2j/8u3Y3Vml3kK1PNi0endKVmqwqFFbFUS81K4reoubg4uNG7/OM4XGOdu+DUw2TZLPk6PeeVnB1cqeRaEy8nPwCOp+wjNSuJVj5duZB+mh3xv3G3Xx/a+d3DjvhfCEs/UyA5Spty/j4MntSFMtWyi+q2rCwOvfFvItesuu19h3z9P+IP7L3t/YhI4Vi/fj3PPPMMbdu2pWnTpnTv3p3333+fs2fPGh2tVDoYGs2nKwKNjiEihWzDtAPEhCQaHUOKGBX4RERERESk0CWnm3l9wXbMWdefqm/xrmAen/47GeYsANy8XRg4tiPN79O6awUpw5rOL5HfkmFN496KT+PpdO0lB06lHMDF5EYt9zsKPFemNZ3d8eu4268vzg4unE45SB2PptT2aEJtj8bU8WjKqZQDBZ6jpKvapCyPfBGAV7nsEZnWzEz2vzCUuB1b8qeDrCyO/fctzPFx+bM/ESkwn3/+OS+++CJeXl589NFHfPvtt/z73//m9OnTvPLKK0bHK3XiUjJ4Zf62G54/iUjJY0nP4pePd2FO13p88jcV+EREREREpNB9smIf4fGpeWp7IDSGnmNXEp2UBoCDowM9Xm5F1xebY3IwFWTMUsliM7Mmai4JlmjuqfAUZZ0rXbNtSlYi4RnB1PFoiqPJqcCz7UvYgI9TGep7tLT37+n4d/HR09GHlCzd2Xw7/NtW4sFxnXDzdgEgKzWVPY8/QNLRQ/naT2bUJY5//E6+7lNE8temTZuYPXs2L774IlOmTKFPnz7cddddPPTQQ/zwww+8/PLLRkcsMtLT0wu8D6vVxusLtnMxj+dPIlLyxJxLYuO0g0bHkCJEBT4RERERESlUfxy+wPK9NzetV3RSOt0+Xsmh8zH2ba0G1uOBj9rj4lHwhaXSwmqz8kf0Qi5lhNKr/BAqu9a6bvvTKUHYsF1zes4sWxZx5sh8KbrFm6M4nLSDDmX6YzJlF3bdHb2IN0fZ28SZo/Bw9L7tvkqrO7rX4P4P2+Pslv3flDkhjp0P9yU97HyB9Be7fTPnF3xbIPsWkdv3zTffUL58eV588cWrPt+tWzcAMjIyGDt2LJ06daJZs2Y88MAD/P777znajh49mvvuu49du3YxYMAAWrZsyaBBgzh8+HCOdkuWLKFfv340b96cu+++m8cee4ygoCAALly4QMOGDVmzZk2O13zyySd0797d/vjnn3+mYcOGHDp0iGeeeYYWLVrQp08ftm/fjtVq5csvv6RDhw506NCBiRMnYrXmHA135swZ/vWvf9GmTRtatmzJ888/T2hoaI42DRs2ZNasWUyYMIGOHTvSvn37m3hnb83UdYfYfiqiwPsRkaLtyNpzHPsj9MYNpVRQgU+kiDGZTLi7u9svWoiIiIiUJDHJ6fx3ye5beq3FauWRKetYticYmy17Xb7abSvz6OSu+Fb2yMeUpdeO+F8ISTtGDfeGZFjTOJmyP8effzqdegAPRx+qul59ytSUrER+vPglu+LX5tgenn6WfQkb2JewgfSsFJIt8fbH4elXL/5uj/uFup7NqORaw76trkdTQtKOsit+Lbvi13Iu7Rh1PZrdxjtQerUcUJd7xtyFo1P2ZYL0iIvsfLA3lrjYAu337FeTSTysO9FFihqLxUJgYCDt2rXD2dn5um1ff/11fvzxR5599lmmT59OvXr1GDVqFOvXr8/RLioqio8//pjhw4czadIkMjIyGDlyJGazGYA9e/bwzjvvEBAQwKxZsxg/fjzt27cnKSnplo7hrbfeomvXrkybNo2KFSsycuRIPvnkEyIiIhg/fjxDhgxh1qxZ/PLLL/bXnD9/nkcffZSEhATGjRvH559/TmxsLMOGDSMzMzPH/ufNm0dISAiffPIJEyZMuKWMeRUYEsWsDUcLtA8RKT7WT95PbOit/b/xZk2dOpVWrVrd9HNF1ebNmxk2bBh33nknLVq0YMCAAcybNw+LJffUp6tWraJ37940adKEBx54AMj+nnjqqado1aoVDRs25NixYzzxxBO88MILhX0oAOhWV5FCYLXZcMhjwc7d3Z3GjRsXaB8iIiIiRnl/yW5iUzJuax9v/7SLY+FxjL6/NQ4mE+X8fXh0ajdWf7iTsMMxN96BXFN05kUAzqUd41zasVzPN/D8+xf4eHMUUZlhNPfuhMl0c/eOhqWfYV9izgu/exKyR3u08elBVbecBcNzace5mHGWR6u+lmN7LfdGtPXtzaHkHYCNtn59qOne8KayCLR/qjHthv69hmJy8Cn2DXsYrnKhI7/Zsiwcff8N2ny3GGcf3wLvT0TyJj4+nszMTKpWrXrddsePH2fdunV8+OGHPProowAEBAQQFhbG9OnT6dGjh71tQkIC33//PfXr1weyr388+eSTHDx4kDvvvJOgoCD8/Px466237K/p2rXrLR/D0KFDGTJkCACVKlWif//+HD58mB9//BGAzp07s2HDBtasWUP//v0BmDZtGr6+vnz77be4uroC0Lp1a3r06MHixYt5/PHH7fv39fVl2rRpBX6Ddlqmhbd/3In1r5ubRETMf63H99i0bji5OBodp9j45ptvGD9+PL169eKzzz7D3d2dzZs389lnn7Fz506mTZuGg0P27zUpKSm8/fbb3HfffYwdOxYvLy8AJk+ezPnz55kyZQre3t74+/vz3//+1/66wqYCn0ghcDCZWLjnApFJt3cx61oqervy2F3VC2TfIiIiIvnl5z3BbDgSli/7mr/1JKcuxjPz2a64ODni4efKQ5915o9JgRxdpylrbtUDlZ7Pc1s/5wqMqDn2um18nMpctc1dfj25y69nnvuq5X4Hw2t8eNXnWvl2pZVv1zzvS/5mcoDuo1rS/L469m3xgXs5OHJYoebIiAjnxKfv03Tc5ELtV0Ru7EbFq3379gHQt2/fHNvvuecexo4dS2pqKh4e2aPsK1asaC/uAdSrVw+AS5cuAdC4cWPi4+MZPXo0/fv3p3Xr1ri7u99y9o4dO9p/9vf3B6Bdu3Y52tSuXZuzZ/8eOb5t2zbuvfdeHB0d7aM5fHx8aNy4ca7pRAMCAgpl9qXPfznAuejkAu9HRIqX6LOJbJ55iO6jWhodpVg4evQon3/+OQMHDmTcuHH27e3bt6devXq8/fbbLFiwgCeeeAKAsLAwMjMzuf/++2nTpo29fXBwMHfeeSedO3e2b7v8fWYETdEpUkgikzIIT0gvkD8FVTgUERERyS/hcSmMXRmYr/vceSaSvuNXE/fXiEBHZwf6vHEnnZ5tAprYQOS6HJ0duPfttjmKe5Eb1hV6ce+ymM3rCVu60JC+RSQ3Pz8/XF1dCQ8Pv267hIQEnJ2d8fPzy7G9fPny2Gy2HNNr+vj45GhzeerPjIzs7/H27dvz2WefcerUKYYPH067du148803iY+Pv6Vj8Pb+e01WFxeXa2a4curNuLg45s6dS5MmTXL82bt3LxcvXszx2nLlyt1Srpux8/QlFu44VeD9iEjxdHBVMBeCom7csBDFx8czZswY7r77bpo3b86jjz7Knj17crS5PKXl6tWr6d27Ny1atGDEiBEkJCQQFhbG8OHDadWqFf369WPXrl25+vj555/p378/zZo1o3Pnznz55ZdkZWVdN9f8+fMxmUyMGjUq13MDBw7E39+fuXPnAtlTj14e2T1s2DAaNmzI6NGjadiwIUeOHGHFihU0bNjQvv7r1aboPHPmDCNHjqRt27a0aNGC+++/n9WrV9uft9lsfP311/Tp04emTZvSo0cPvvvuuxu/wf+gEXwiIiIiIlLgxvy4k+R0c77v92J8Kl0/Xs7il/rQoIofAHcNbkiZ6t6sGbcHc/r1f9ETKY2c3Rzp/0E7arWpBGRfYAhfupDTX3xqaK6zMyZRPqA7rhUqGZpDRMDJyYnWrVuzc+dOLBYLTk5Xv4To6+uL2WwmISEBX9+/p9mNjo7GZDLlKLLlxQMPPMADDzxAbGws69evZ+zYsTg5OfHpp5/ap8y8vGbfZYmJiTd5dNfm6+tLly5d7FN7XsnT0zPH44IevZecbuadn3ahmTlF5Jps8PsX+3liVo8Cn6rzamvUWa3WHI+zsrJ47rnnOH/+PK+//jrly5dn/vz5PP300yxatIimTZva2x49epS4uDjefPNNkpOT+fjjj3nvvfcICwtjwIABPP3008ycOZNRo0axceNG+/+Dv/32WyZMmMBTTz3F6NGjOXPmjL3A9/rrr18z/549e2jYsCHVqlXL9ZyDgwPdunXj22+/5dKlSzz88MPUqFGDt956i/fff58mTZpQoUIFHn30Ud566y1q1arFiy++aL955J9CQkIYPHgwVapU4Z133qFChQqcPHkyx00zn3zyCYsXL2bEiBG0aNGCwMBAPv/8c1xdXXnssceu/49xBRX4RERERESkQH23+Ti7z0QW2P4zLVYe+OI3vni8A31b1MRkMlGvY1UemdSFFe/tIDkqrcD6Filu3HxcGPhJByrfURbILu6FzJ5G6HczDU4GWakpnJn8GY0/nmh0FBEBnn76aZ5//nm++uorRo4cmev5TZs22actW7NmDYMHD7Y/t2bNGho3bmyfnvNmlS1blocffpjNmzcTHBwMZI+Yc3Z25syZM/Z2mZmZuUaG3I727dtz6tQpGjdujKOjsetajV8VSHhciqEZRKToiw9LZse8Y3R+tumNG9+i1NRUmjRpctXnrvz//J9//klQUBBz5syxT2HZqVMnevfuzcyZM5k6daq9bXJyMl999RVly2afk544cYJvvvmGDz74wF7gqlixIv3792fHjh307NmT5ORkpkyZwrPPPsurr74KZE/H7OzszLhx4xg+fDhlypS5as5Lly7RsOG11+quUqUKABEREbRo0cLetl69erRs2RKAatWq4ebmRtmyZe3brmbq1Kk4OzuzcOFC+9p9HTp0sD8fGhrK999/z4cffmj/7uzQoQPp6elMnz6dwYMH53lNPxX4RERERESkwJy+lMCk34IKpa9XF2znWHgcr9zTApPJRMW6fgyZ2o0V/93BpRNxhZJBpCjzruDOwHEdKVcze4o6m83KyfEfErFyqcHJ/ha1YS2xOwdStl0no6OIlHpdunTh2WefZerUqZw+fZp+/fpRpkwZLly4wNKlS0lKSmL58uX07t2bcePGkZ6eTu3atVm5ciX79+/nf//73031N2XKFOLj42nbti3lypXj5MmTbNmyhWHDhgHZIyx69erFggULqFWrFmXKlOH777/HZrPl22i6l156iUGDBjF8+HAeeeQRypcvT3R0NLt37+bOO+/kvvvuy5d+bmTzsXCW7A4ulL5EpPjbt/gUDQKqUanB1Ytbt8vNzY3vv/8+1/affvopx7STe/fuxcvLK8f6dM7OzvTq1StHO4A77rjDXtyDv9dKvbIQdnlbREQEAPv37yc1NZW+ffvmGFF4uTh26tQp2rZte+sHmk927txJnz597MW9f9q+fTsAvXv3znUcs2fP5uLFi1cdaXg1KvCJiIiIiEiBMGdZeWvhDjIshTdN5uyNxzh5MYGpwzrj7OiAZzk3HpkYwNrP93HyzwuFlkOkqClb05sHx3bEu2L2Xda2rCyOvPMKMZs3GJwst1MTP+Gu75fj8Nd0fCJinDfeeINWrVqxYMEC3n77bdLS0qhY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zs5Ozz//vP744w/FxsYac+3eL2fOnIqJiVFISIhy5sxpLL9586ZMJpPVyGYP6w0YFBRk9frmzZuSpDx58hhxbt26lWS/W7duWcVNLs7Fixf1zz//aNasWWrcuLGxPDIy8oHlSSxnzpyqU6eO3nnnnSTrEubpA4AHeXSGCY9l//79ev7559WrVy95eHjI399fXbt21eDBg1N1nHPnzilXrlxJLibFihXTuXPnkmw/e/ZszZw5U0OHDrUa/xkAAAAAsrLIyEiZTCarRsCffvrJGM7qfmazWVWrVlWvXr10584dBQYGGssTevwBAIDM8cYbb+jGjRuaM2dOsut37typSpUqSZI2b95stW7z5s0qXbq00XvvUX7++Wer11u2bJGXl5cxjHelSpW0bds2q3uK33//XaGhoUYZHiThniLx8J5Xr17V4cOHrbZLWB8dHW21vGbNmjp79qyKFSumcuXKWf3z8/NL0fkByL7owZdOvLy8dOzYMeNL5OMKDQ1Ndp49Nze3JE+qhoeHa+rUqXr55Zf1+uuvP1HcxCwWi8LDw5/oGCaTSU5OTmlUooeLiIgwxrp+GuITO+NjZ3Z8Ymd87MyOn11jp5bFYnnkHAsAgOwtPj5eR44cSbI8V65cql69uiRp6NCh6ty5s/79918tWrTI6M0nSSdPntSECRPUokULFSxYUHfu3NHcuXNVoEABY5irYsWKac2aNdq0aZMKFy4sDw8P+fj4ZMj5AQCAe+rVq6cePXpoxowZOnPmjF588UV5eHjoypUrWrNmjcLCwrR+/Xo1bdpU48ePV2RkpHx9ffX999/r8OHD+vLLL1Mc648//tCECRNUq1Yt/f7779qwYYNGjBhhjK7Wp08fde7cWb1791a3bt108+ZNTZo0SeXLl1e9evUeeuyiRYsqX758mjRpkuLj4xUeHq7p06fLy8vLartixYpJkpYtW6bGjRvL0dFRfn5+ev3117Vx40a98sorevXVV+Xt7a2goCD99ddfyps3b5q28QJ49pDgSyd9+vTR/v37jT/Yjo6Oatq0qWrWrJluMR0dHVWuXDlt2rRJbdu2feQTJikVExOjEydOPNExnJycVLp06TQpz6OcP39eERERT018Ymd87MyOT+yMj53Z8bNr7MfBECMAgIeJjIxMdg7xDh06aOzYsRo3bpxmzpyp3r17q1SpUpo2bZoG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fvjhB7355psPPMbdu3c1d+5cSZKjo6PeeecdlSpVSsHBwbp48aJ27Nghk8mUIefzKMHBwerZs6euXbsmSfLy8lL37t3l5+enu3fvav/+/dl6uIz4+HjFxMTI1dVVlStXzuziZKis9D4GADy76tatq969eyskJER79+7VihUrFBMTox07duiDDz7Ql19+aWxbrly5TCwpHiUhofbvv/9q0qRJCgsLU0BAgObOnasRI0Y8dN/w8HA5OzunOmZgYKDxc5cuXazuXbLbvR0ApNbSpUuN9pEaNWqoa9eucnZ21tWrV3X06FH98ssvmVxCwNr+/ft16dIlY+StzZs3KzQ0NJNLlfXZ2tpq9OjR6ty5sywWi7799lt16NBBzz33nLZv365ff/1VkuTk5GSV+MtIj3uvCDwKCT4gGfc3viQe+rFkyZJWX7bv3LmjKVOmaOvWrbp69apsbW1VvHhxtW/fXp06dbL6kp6QDCxQoIAWLlyocePGaf/+/bK3t1eLFi00ePDgR/6xT+g6L0nNmjVTs2bNJEmHDx/WwoULJd17ivxhzpw5Yzy5Urdu3STJwD59+igiIsJ4vW/fPr366quSpLZt22r8+PHJntP27duTjffjjz9q9uzZunDhggoWLKi+ffsmGZLgQRYuXGgk91xdXbV69WqrJ6gbN26s3r17y9bWVpJ0/fp1TZ06VcePH9f169d1584dubi46LnnntOrr76qxo0bS7o3T+DQoUOtYiVO1p46dUqSZLFYtHbtWq1atUqnT59WbGysihQpovbt26tbt26ysbGeynTZsmVatGiRAgMDVbJkSb3//vvasGGD1q1bJynpkK579+7VokWL9Ndff+nu3bvKlSuXatSooT59+qhIkSLGdomHAhs7dqwCAwO1atUqBQQEaPHixZL0wN9RUFCQ5s6dqx07dujatWtycnKSv7+/+vXrl6R324oVK/Tdd9/p/PnziomJkYeHh4oVK6ZatWqpZ8+eKfiN3RMXF6eZM2dq1apVun37tsqVK6ePPvpIZcqUkST973//08GDByVJv/zyiwoWLGjs+9ZbbxlfxNasWaOyZcsmGyO172NJGj9+vI4cOaIrV64oODhYZrNZRYoU0UsvvaTXXntNdnaPvizGxMRo6dKl2rhxo86dOydJKlGihF555RW1bt3aatt9+/Zp9uzZ+ueff3T37l25urrKx8dHFStW1DvvvGP1RD4AIGvKlSuXcW/YqFEj1apVS3369JF0b7isvXv3qkaNGpKsh2lKuNeQUn79jYuL04oVK/T999/rzJkziomJUb58+VS9enWNGTPG2O7OnTuaN2/eI+9PEw9RWbVqVX3zzTfGMZIr6/33hC+++KKmTp2q06dPK1euXHrzzTeN9UOGDDHuf6R7DVoJ91r3x0qsT58+Rq+2devWqXTp0sa64cOH67vvvpMkffXVV6pXr55OnjypadOm6ciRIwoNDVWOHDmUL18+VahQQX369JG3t/fDf4GJJPweK1eurFu3bhmjBBw4cCDZ+nr77bc1ceJEnThxQi1atDDuv44fP665c+fq4MGDCgkJUc6cOVWpUiX16tXLuK9J7l70ueeekyT1799fbdu2TfK7edw6BYBn1fHjx42fhw4davWdvmPHjvr444+ttv/zzz/1zTff6OTJkwoKClJkZKTc3d1VqVIl9e3b1/g7/CgnT57UV199pf379ys4OFgeHh6qW7euBgwYoHz58hnbRUZGatq0adq2bZuuXbsmOzs7eXp6qnTp0mrdunW69iI6cOCA5s+fryNHjujOnTvy8vJSkyZN1K9fP+XMmdPYLqV1kpJrUOJ2i08//VTXr1/XihUrFB4ervr162vUqFGKj4/X2LFjtX37dtna2qp58+b6+OOP5eDgYBw7Nd/b06KdLaO4uLjo7t27Wr16td577z1J93r0JV6XnJTe10lJ62P8+PHat2+fzGazVV2ntE0ssT/++EOTJ0/WiRMnktz3PUhG3tdVrFhRHTt21MqVKxUXF6dPPvnEeE8k6NevnzGUbUrbysLDwzVhwgT9/fffCggIUGhoqBwcHFS8eHF16NBBL7/8srFtSu8VgbREgg94AiEhIercubPRyJ/g6NGjOnr0qPbv36/Jkycn2S8sLExdu3bVzZs3Jd27WHz77be6fPmy5s+f/9CYiZNDmzdvVsWKFWUymbR582ZJ93oyJST9HsTFxcX4ec+ePVqxYoXq169vdSPq5OT00GOk1NatW3X69Gnj9dmzZzVo0CCZTCa99NJLj9z/xx9/NH5+/fXXkx0eKfG8KP/991+SHn0hISHat2+f9u3bpwkTJqhNmzYpLv+QIUO0fv16q2WnTp3SZ599piNHjliNi554zG9J+vvvv9WzZ08VLlw42WMvW7ZMn3zyiSwWi7EsICBA69at09atW7V48WKVL18+yX5z5sxJMlzpg1y7dk1dunRRQECAsSwmJkY7d+7Unj17NG3aNOPmY/369Ro5cqTV/oGBgQoMDNS5c+dSleAbP3681Q3hgQMH9Oqrr2r16tXy9fVVhw4djATfxo0b1a9fP0lSVFSU9uzZI0kqUqTIA5N70uO9j5ctW2YkBRPq4p9//tE///yjM2fOWP3+khMTE6OePXtq7969VsuPHj2qDz74QKdPn9bgwYMlSefOnVOvXr0UGRlpbHf79m3dvn1bf//9t7p160aCDwCeQQ0aNFDNmjWN69mmTZuMBF9yUnr9jYmJUZ8+ffTbb79ZbXvx4kVdvHjRSPA97v1pau3fv18bNmxQfHy8pHv3YGPHjlXx4sVVs2bNxz5uq1atjIagLVu2GA1BcXFxxgNAuXLlUq1atXT79m298cYbCgoKMvYPDg5WcHCwTp48qebNm6cqwZdY4qFVY2Jikqy/cOGCunfvnmTI1W3btumdd96x2ufmzZvasmWLtm/fbnXvBQB4Mom/E06dOlXdu3dX+fLljYe07/8+ePjwYW3ZssVq2Y0bN7R582bt3LlTa9asUbFixR4ac+fOnerfv7/V98rAwECtXr1aO3fu1PLly40HWMeMGaM1a9YY28XExBhTjTg6OqZbgm/VqlUaMWKEcY2W7k1xsnjxYu3cuVMrV640knxpUSfJ+eqrr3Tp0iXj9Q8//KDQ0FCFhITo6NGjxvKVK1fKw8ND7777rrHscb63P0k7W0Z58cUX9d1332ndunV65513dOHCBeMhopdeekkrV65Mss/j3teFhISoU6dOCg4ONpYlV9cpdejQIW3cuNHoUJDS+76Mvq97//339fPPPysoKEgHDhzQ66+/brwPixcvrjfeeENS6trK7t69qxUrVljFiYmJ0ZEjR3TkyBFdv3492aGAH3SvCKQ1EnzAE5g8ebJxkS1ZsqTefvttBQcH64svvlBISIh++OEHNW7cWC1atLDaLzQ0VGXKlNHo0aMVEBCgiRMnKiIiQrt379b27dvVsGHDB8asXLmyhg0bpqlTp+ratWt6++23jXWVKlXSxx9//MCEUoLChQvL29tb165d0507d4xGpXz58qlmzZrq2LGj/P39H7darJw+fVqvvvqqateurU2bNhlji48fP17NmjWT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YsQIvvrqqwId780333T+gSQiIiIiIiIiIlLYpkyZwl133cXzzz9/0fomTZrQp08fnnvuOSZPnlwgCT4RESl42qKz+FKC7x9++uknZs+ezcMPP8xjjz3mLK9fvz533nknP/xQ8J90qFq16pUb5UNWVhaenp5XbigiIiIiIiIiInIZBw4c4Omnn75iuy5duvDll1/egIhERETkQkre/sN7771HaGgoDz/88EXrW7VqBUB2djYTJkygWbNmVK9ene7du/Pdd67Lt8eMGUPXrl356aef6Nq1K9WrV+eOO+5gy5YtLu1at27N//3f/7mUbd68mb59+1KrVi3q1q3LyJEjOXPm/F7SR48eJSYmhi+++IJx48bRsGFDevbsCcAff/zBvffeS926dalduzbdunXTH1oiIiIiIiIiIpJvpUuXZsOGDVdst2HDBkqXLn0DIhIRkathvA4PKRq0gu8CVquVTZs20b59e0wm02Xbjho1ip9//pnhw4cTHR3N119/zbBhw5gxYwZt2rRxtjt16hQvvPACw4YNw9/fn9mzZzNgwABWrlxJSEjIRfvevHkzffr0oUWLFkyZMoXMzEymTp3Kww8/zPz5813antsCYdKkSdhsNtLS0hgyZAh169Zl8uTJmM1m9u3bR0rKlQ9bFRERERERERERARg4cCDPPvsshw8fpmPHjkRHRzuPmElNTSUuLo4VK1awZMkSXnzxxUKOVkRELkUJueJLCb4LJCUlYbFYCA8Pv2y73bt3s3LlSl544QV69+4NQPPmzTl27FieBF9SUhJTp06lcePGADRo0IAWLVowb948Ro4cedH+J02aRGxsLG+++SYGgwGASpUqOVcDXrineeXKlXn55Zedz7dv305qaiqPP/44MTGOwzPPjS0iIiIiIiIiIpIfPXv2xNvbm+nTp7N48WLne1Tn2O12IiMjee211+jSpUshRSkiIvLfpQTfRfzzD5Z/+uOPPwDo2LGjS3mnTp2YMGECGRkZeHt7A+Dn5+eSYPPz86NJkyZs3br1on1nZmayadMmnnzySXJzc53lkZGRlC5dmu3bt7sk+Fq2bOlyfbly5fD19eX555+nT58+NGrUiODg4CvftIiIiIiIiIiIyAW6dOlCly5dOHLkCHFxcc4dovz9/YmOjqZs2bKFHKGIiFyJVvAVX0rwXSAwMBAPDw+OHz9+2XbJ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XXn66tq1K5mZmcyePZtZs2YRFRXFm2++Se3ata/DLBQcJfjkiiwWC5mZmXh5eRV2KEVWZmYmBw4cICoqSvN0CZqj/NE85Y/mKX+udZ6U3BMRERERERERkYKyevXqfLVr3LgxixYtumwbs9nM6NGjGT169GXbVahQgXnz5l1xzJ49e9KzZ898xVdUKMEn+WK3F50sf1Fkt9vJzMzUPF2G5ih/NE/5o3nKH82TiIiIiIiIiMh/m1Gf3y62lOATEREREREREREREREphrRBU/FlLOwARERERERERERERERERCT/tIJPRERERERERERERESkGDKgo1uKK63gExEREREREREREREREbmJaAWfiIiIiIiIiIiIiIhIMaQz+IovJfhERERERERERERERESKISX4ii9t0SkiIiIiIiIiIiIiIiJyE9EKPhERERERERERERERkWLIaLAXdghynSjBJyIiIiIiIiIiIiIiUgxpi87iS1t0Sr4Y9F+ByzIYDHh5eWmeLkNzlD+ap/zRPImIiIiIiIiIiMh/mVbwyRWZzWa8vLwKO4wizcvLi6pVqxZ2GEWa5ih/NE/5o3lysNnsGI1KcoqIiIiIiIiIyMXpnaPiSwk+yZf3f9xJQnJGYYchIiJ/KxXgzf0tleQUERERERERERH5L1KCT/IlITmDo2fSCjsMERERERERERERERHJJ4PBXtghyHWiBJ+IiIiIiIiIiIiIiEgxZNAencWWsbADEBERERH5N3766Sfuu+8+GjVqRGxsLG3atGHChAmkpqa6tFu9ejW33XYb1atXp0OHDixatChPXxaLhVdeeYWmTZtSq1Yt+vfvT1xc3I26FRERERERERGRq6IVfCIiIiJyU0lKSqJGjRr06dOHwMBA/vrrL6ZPn85ff/3Fe++9B8DGjRsZOnQod911F2PHjuXXX3/l6aefxsfHh44dOzr7eumll1i2bBljxoyhZMmSvP322/Tr14+lS5fi5+dXWLcoIiIiIiIiUiCMWsFXbCnBJyIiIiI3le7du7s8b9iwIWazmWeeeYYTJ05QsmRJZs6cSY0aNfi///s/ABo1asSRI0eYNm2aM8GXkJDAwoULee6557jrrrsAqF69Oq1ateKzzz5j0KBBN/bGRERERERERAqYzuArvrRFp4iIiIjc9AIDAwHIycnBYrGwYcMGl5V6AJ07d2b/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y7b5+uuvnd+HhoYyY8aMPG169uzp8tzDw4ORI0cycuTIi/Y5ceLEPGX+/v7s2bPHpeyfzz/88MM811WpUiVPO7PZzNChQxk6dOhFxw8JCeG11167aJ2IiIiI3Bw61nTsvPDbvgTOZFgp5QNtYiOc5SIiIiIiIiIixTLBJyIiIiJys/I0udOjXjQNIoPZvGMXtWOrEB4aWNhhiYiIiIiIyM1IW3QWW0rwiYiIiIgUQYHeZkr5mQnUuXsiIiIiIiJylbRFZ/GlH62IiIiIiIiIiIiIiIjITUQr+ERERERERERERERERIohg1FbdBZXSvCJiIiIiIiIiIhIoQvevP/GDWZocOPGKjHkhg1lHL7mxo314q83bCzDHUtv2Fh4tLtxY/n2uHFjmVvdsKEMNaffuLEqvHjDxnrGvueGjVWQdARf8aUEn4iIiIiIiIiIiBQ6+9HXb8g4hjKj4PjUGzIW4cOxxz13Q4YyRL8ASR/fkLEIvBfb3LY3ZChj/++xHxp/Q8YylB97Q18b8MeNGYu62Dc+eENGMtR7m+wOVW7IWB7f7sK+a9QNGctQ5XXio8vfkLFKxx26IePIzU8JPhERERERERERERERkWLIYCzsCOR60Y9WRERERERERERERERErqvly5fz0EMP0bx5c2rVqkX37t1ZuHAhdrv9ou2///57YmJi6Nq1a5661NRUxo4dS4MGDahduzaPPvooJ0+ezNNu06ZN9OrVixo1atCqVStmzZqVZzy73c6sWbNo2bIlNWrUoFevXmzZsqVA7vl6UoJPRERERERERERERESkODIaCv5xlebNm4eXlxdjxoxh5syZNG/enGeeeYYZM2bkaZuVlcX48eMJDQ29aF/Dhw9n3bp1PP/887z++uscOHCAQYMGYbVanW0OHTrEgAEDCAsL45133uH+++9n2rRpvPfeey59zZ49m2nTptGvXz/eeecdwsLCeOCBBzhy5MhV3+uNoC06RUREREREREREREREiiHD1efjCtzMmTMJDg52Pm/cuDFJSUnMnTuXhx9+GKPx/Jq0d955h/DwcMqUKcOOHTtc+tm8eTNr165lzpw5NGvWDICoqCg6d+7MypUr6dy5MwBz5swhKCiIyZMnYzabady4MYmJibz99tv06dMHs9lMdnY277zzDg888AD9+vUDoG7dunTs2JE5c+bw/PPPX99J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06ZNvP7663h4eHD33XcD8OSTT3Ly5EnGjRtHSEgI8fHx7Nix41/9DERERET+KTMzk3Xr1rFp0yb279/P2bNnMRgMBAUFER0dTZ06dWjSpMk1bdMucORMGvHJjt0xcqw2cm1gt9pwNxpJSMrgyJk0reITERERERGR/FM+rti66gTfgQMHGD16tEty7xw3Nzc6duzIK6+88q/7XbJkCR4eHrRv3x6TyUSHDh345ptvSE9Px8fHh+nTp2Mymfj000/x9XWcQdKkSROXuD799FNGjBjBkCFDnOUdOnRwfv/mm28SEBDA3Llz8fBwvEFSp04d2rRpw4IFC7j33nvZtm0bgYGBjB492nldy5Ytnd9fqX737t2sXLmSF154gd69ewPQvHlzjh07lifBl5yczOzZs6lZs6az7J8JvsOHD/PRRx/xwgsv0KtXL+d9Z2VlMWPGDHr16oXRaGT79u08/vjjdO7c2Xntv02yioiIiJyzZ88e5s6dy8qVK8nIyMDT05NSpUoREBCA3W7nwIEDrF+/nvfeew8vLy86dOhA//79iYmJKezQb1pJ6dlk5+Ti5mbAzQgYIC0rB2uurbBDExEREREREZEi4qq36PTz8+Po0aOXrD969KgzAZdfVquVFStW0KJFC/z8/ADo1q0bmZmZzq0tf/31Vzp06HDJvn/99Vfsdjt33XXXJcdZt24drVu3xs3NDavVitVqxd/fn6pVqzpXu1WtWpWkpCTGjBnDunXryMzMdOnjSvV//PEHAB07dnQp79SpEzt37iQjI8NZFhgY6JLcu5hffvkFgPbt2ztjtlqtNGnShFOnThEfH++M67333uOTTz7h0KFDl+1TRERE5HKGDx/O7bffTlxcHMOGDePrr7/mjz/+YMWKFcyfP5/PP/+cb7/9lk2bNjl3Kjhw4AC33347jz/+eGGHf5OyY821YQesNhs5ublYbY7nObk2wH6F60VEREREREQuoC06i62rXsHXokULPvroI2JjY+nSpYtL3bJly/j444/p1q3bv+pz3bp1JCYm0qpVK1JSUgCoVKkSYWFhLFmyhB49epCUlESJEiUu2UdSUhLu7u6EhIRcss3Zs2d5//33ef/99/PUmUwmABo3bsyrr77KBx98wIABA/Dw8KBDhw6MHTuWwMDAK9YnJydjMpkIDAx06T80NBS73U5qaqpzC6vQ0NArzs3Zs2ex2+00atToovXx8fFEREQwZcoUpkyZwtSpU3nhhReIiori8ccfp3379lccQ0RERORCRqORRYsWUaVKlcu2c3NzIyYmhpiYGB544AF27drF7Nmzb1CUxUtqZg5Gox1bru3vXVQM2O127HY7RqOR1MycQo5QRERERERERIqCq07wjRo1ii1btjBq1CgmTpxIZGQk4Dgj7/Tp00RHRzNy5Mh/1efixYsBeOqpp3jqqadc6s6ePcuZM2cIDAzk5MmTl+wjMDAQq9XKmTNnLpnkCwgIoEWLFtxzzz156nx8fJzfd+/ene7du5OYmMiqVauYMGEC7u7ujB8//or1AQEB5OTkkJycTEBAgLPP06dPYzAYnCsUAQyGK2e8AwICMBgMfPLJJ84k5IWioqIAKFGiBBMmTMBms7Fjxw5mzpzJiBEjWLFiBWXLlr3iOCIiIiLnTJ48+aquq1KlylVf+1/n6wNG91zc7DZybXbHgj0DuLkZMLrb8fW5YhciIiIiIiIi52nFXbF11Qm+4OBgvvzySz777DPWrFnD8ePHAceKu0GDBtGrVy/n+Xb5kZmZyapVq2jbti19+/Z1qTt9+jSPP/44y5Yto3Hjxnz77beMGjXqott0NmrUCIPBwKJFixg8ePBFx2rcuDF//fUXVatWvegZghe71549e7JmzRri4uLyVV+3bl0AVqxY4Twz79zzqlWrOlfv5Vfjxo0BxwrF1q1bX7G90WikRo0aDB8+nNWrV3Po0CEl+ERERESKOD8fA0bPJHKzfcFgxe5mxYA7uTZ3jJ4p+PnoH2YiIiIiIiLyL1z1QW1S1F11gg/Aw8OD+++/n/vvv/+aA1m1ahUZGRn06dOHhg0b5ql/9913WbJkCa+88go//vgj99xzDwMHDiQsLIz9+/eTmZnJoEGDiIqKonfv3rzxxhskJyfTuHFjsrKy+PHHHxk2bBglS5bk0Ucf5a677mLAgAH873//IzQ0lNOnT/Pbb79Rr149unbtyrRp00hKSqJBgwaEhISwd+9efv75Z/r16wdwxfrKlSvTvn17Jk6cSFZWFlFRUXzzzTds3ryZt95661/PT1RUFPfeey9PPvkkAwYMoGbNmuTk5HDw4EE2bNjAW2+9RWpqKgMGDKB79+5ERUWRk5PDhx9+6DxfUERERKSgpaamsmnTJjw8PKhVqxaenp6FHdLNzW4n22cvtqwyGC3BGGweYMzF5nESi89RsOsMPhERERERERG5xgRfQVqyZAnh4eEXTe4B9OjRg/Hjx2M0Gvnss8+YNGkSL7zwArm5uURGRrqs1nv22WcpU6YMCxYs4P333ycwMJD69es7t98sX748CxYscJ5Tl5GRQVhYGPXr1ycmJgaA6tWr8/7777N8+XLS0tIoVaoUAwYM4KGHHspXPcBrr73G5MmTmT17NklJSURHRzNt2rR8rcC7mHHjxhEVFcX8+fOZMWMGPj4+REVF0bFjR8CRcK1UqRIffvgh8fHxeHp6Ehsby5w5cwgODr6qMUVEREQAFi5cyMGDBxk1apSzbN++ffTv35/Tp08DUK5cOd59913tGnANkrPTsRus4JGMAQ/suSYMbjngkYzNYCU5O72wQxQREREREZGbibboLLauOsH3z200/8lgMODh4UGpUqVo2LAhHTp0wN390sO9/fbbl+3vnysFZ86cecm2RqORgQMHMnDgwEu2iYyMZOrUqZesb9WqFa1atbrqegBPT0/Gjh3L2LFjL9lm4sSJFy1v2LAhe/bscSkzGAzcd9993HfffRe9xmw289JLL102JhEREZGrMXv2bJo2bepSdu7c32nTppGTk8OLL77IlClTdP7eNTFgyg7HbgnE7paN3ZiOweCByVIak8UL0D/MREREREREJP8M2qKz2LrqBJ/dbufEiRMcPnyYgIAAIiIiADh27BjJycmUL18eX19ftm7dyueff86sWbOYO3euVpKJiIiI3GRsNhtHjhyhRo0azrK0tDR+/fVXnn76adq1awfAyZMnmTNnTmGFWSwEmgPxyA3F6paFh4eRXKsJN3cj2dlWPKyhBJoDCzvEIicpw0JCqoXSGZZ/fc61iIiIiIiIyM3qqhN8jz32GI888ggTJ06kW7duuLm5AZCbm8s333zDK6+8wiuvvELNmjX58ssveeaZZ5g8ebJWmImIiIjcJPr06YPBYMBqtWKz2Zg7dy5ffPEFABkZGeTm5rJw4UJWrFgBQHJyMqdPn3bu9HDHHXfQo0ePwgr/pmSwmYnwLcGRtKNYbTnk2m0YbDa8zCYifEtgsJkLO8QiIyvHyoqth/ntr3gSTieyLv5PGlQsTcea5fA0FZmTCERERERERAqXtugstq76X76vvvrqRd+0cXNz4/bbb2fv3r1MmDCB+fPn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8xEZGUlSUhIRERFomkZRUREHDhzAbrej1+vp0qULn3zyCW3atKns8P+VNmUeJCPPjf9zeNrhLwAdGXluNmUepHM9KUEphBBCiGDXX38933//PbfcckuFJvq+++47Jk+eTE5ODnXq1GHw4MFcccUVQX3WrVvHgAED2LJlS4VdVwghRAWqQiU6T2TVqlVUq1aN0NDQE7bb7XZ27NhBx44dA8fS09NJSUkJ2kcP/Em+9PR0ABwOB1lZWaSmppbroygK6enptGvXLtD/+H516tThk08+oaysDIvFcs73+U846wTfa6+9RmlpKd999x3R0dFBkwvQvXt3Fi5ceK7xCSGEEEKIStS6dWtat25Nfn4+v/32G2vXriU9PT2wQi8yMpIrr7ySFi1acNlllxETE1PJEf+7bczIAk0BNBQFNBQU/HvroClszMiSBJ8QQgghyklLS2P+/Pn07duX66+/nqSkpBO+GXnllVee9pjz58/n8ccfp1OnTnTp0oVVq1YxfPhwbrzxRl544QX0en1F3oIQQoh/kW7dup2yff78+ac1zsqVK5k9ezaPPfbYSfuMGTMGRVG45ZZbAsfsdjthYWHl+kZERLBx40YAiouLAQgPDw/qYzKZsFqtFBUVBcYymUzl9rENDw8PfLD5gkvwLV26lDvuuIO6detSUFBQrr1GjRqnLOMkhBBCCCH+PaKjo7nxxhu58cYbKzuUC5viT+6BgnZ48Z4WaNQOtwshhBBCBPvvf/8b+Ps777xzwj6KopzRKrsJEyZw8803B+2rPGvWLJ5//nmysrJ49913CQkJOfughRBCnB/nUFLzn5Sdnc2oUaNo164dt99++wn7zJw5k+nTpzN69GgSEhLOc4RV31kn+MrKyk5YL/WII+U6hRBCCCGEEKenQ50avKtsR9XKt+kUf7sQQgghxPE+/fTTCh9z586djBw5MujY1VdfTb169Rg6dCgDBw5k4sSJFX5dIYQQVd/prtA7GbvdzpAhQ4iMjOS9995DpytfR3TRokU8++yz3HfffVx//fVBbeHh4YHKQscqKioiIiICILDC78hKviPcbjdOpzPQLzw8HLfbjcvlClrFZ7fbURQl0K8qOusEX506dfjrr78YMGDACdvnzZtHo0aNzjowIYQQQgghLjY1o6LRGTz4PEaO/YylBugMHmpGnfwDdkIIIYS4eLVt27bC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ZkJfXx9dunTB2LFjpT7P1KlTkZycjI0bNwIAevToAS8vL0yaNKlM/bK0tERYWBhiY2OhoKCAli1bYsuWLWjWrFmZzkdERERERETUx6QzAODq87t4l5UGg7q14dLCSrSdxL3PyMGbtBwYZORIvQwHEREREVFpMMEnA2dnZzg7Oxe7//79+xLbxowZgzFjxoh+rlOnDpYvX/7Fz37+c3BwcJFtzp07F3Pnzi2p20RERERERESlUltZBUPa2MPWsBVu3PkfLM3M0VBbv7K79dXJys1D5K0XuPbwNd68S0LU6zvo1MIALu2MoarMIRgiIiIikh+uwUdEREREREREUqmnWheGavVQT7VuZXflqxR56wXO/RMHBQUBdNSUoKAgwLl/4hB560Vld42IiIiIqhkm+IiIiIiIiIiIZJScno0bT99CR10VOnVVoayoAJ26qtBRV8WNZ++QnJ5d2V0kIiIiomqECT4iIiIiIiIiIhmlZOQgPScP6qrKYtvVVZWRkZ2LlIycSuoZEREREVVHTPAREREREREREclIU00FdVSUkJaVK7Y9LSsXarWUoammUkk9IyIiIqLqiAk+IiIiIiIiIiIZ1atTC5ZN9JCYloXED1nIzS9A4ocsJKZlwbKxLurVqVXZXSQiIiKiaoQJPiIiIiIiIiIiOXBpZwynNg1RIAQSM/JQIASc2jSESzvjyu4aEREREVUzSpXdASIiIiIiIiKi6kBVWQnfdWiKTo21cfOff2HRxhSGulqV3S0iIiIiqoY4g4+IiIiIiIiISI601FTQQF0FWlx3j4iIiIjKCRN8RERERERERERERERERFUIE3xEREREREREREREREREVQgTfERERERERERERERERERVCBN8RERERERERERERERERFUIE3xEREREREREREREREREVQgTfERERERERERERERERERVCBN8RERERERERERERERERFUIE3xEREREREREREREREREVQgTfERERERERERERERERERVCBN8RERERERERERERERERFWIUmV3gKqGxsaNKrsLRDUOf++IiIiIiIiIiIiIqChM8JFUFnvMquwuENVI+fkFUFTkZGsiIiIiIiIiIiIi+j8cNaYvysnJQWZmZmV346uWmZmJu3fvMk4lYIyk83mcmNwjIiIiIiIiIiIios9x5JikIhQKK7sLXzWhUIjMzEzGqQSMkXQYJyIiIiIiIiIiIiL6Eib4iIiIiIiIiIiIiIiIiKoQJviIiIiIiIiIiIiIiIiIqhClyu4Afd1yc3MBAI8ePYJAIKjk3ny9CsspMk7FY4ykwzhJh3GSztcWp5ycnK+iH0TlLTc3F0KhELdv35bpPF/b7/DXinGSDuP0ZYyRdBgn6cgrTnx+IiIiIqLiCIRc6IlKcPPmTQiFQigrK1d2V4iIqIrLzc2FQCCAhYVFZXeFqFzx+YmIiOSFz09EREREVBwm+IiIiIiIiIiIiIiIiIiqEK7BR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdEREREVMEeP34MNzc3tG/fHnZ2dli5ciVycnK++DmhUIht27aha9euMDc3x9ChQ/H333+Xf4crSVnjtGfPHkycOBGdO3eGiYkJIiMjK6C3lacscUpISMDKlSvRv39/WFhYwN7eHrNnz0ZcXFwF9bpilfVe+vnnn9G9e3e0b98eHTt2xIgRI3D58uUK6HHlKGucPhUQEAATExNMnDixnHpZ+coaJ0dHR5iYmEj8Lzs7uwJ6TURERETVDRN8NZSHhwdiY2OL3Pf777+jX79+aNu2LXr06IEjR46I7Y+NjS1yoOTGjRuwsLDA2LFjq+QXlKJikp+fD39/f4wYMQLW1tbo1KkTRo0ahb/++kvi8zk5OfD29oadnR3at28PNzc3PHnyROwYHx8fWFhYSHx2xYoVaNWqFQ4dOiTfiyoHJd07hf755x+YmpoWea2ME5CdnY0NGzbA0dERbdq0QdeuXeHt7S12jDQDuCEhITAxMUFSUpLY9qCgIJiYmGDjxo1yvabyUFycCn/3XFxc0K5dOzg5OcHb2xvp6elix1XH+6m4mERFRWH27NlwdnaGiYkJfvvttyI/L01MAOkGphwdHSXaSUxMRK9evdCtW7cv/i0goqKlpKRg9OjRyM3NhY+PD2bOnImDBw9ixYoVX/ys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ERERERERERERVSEs0UlERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIUwwUdERERERERERERERERUhTDBR0RERERERERERERERFSFMMFHREREREREREREREREVIX8PxPwKCbDRXjsAAAAAElFTkSuQmCC"/>
</div>
</div>
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>✅ All 9 charts saved!
</pre>
</div>
</div>
</div>
</div>
</div>
<div class="jp-Cell jp-MarkdownCell jp-Notebook-cell" id="cell-id=62d19fb6">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea"><div class="jp-InputPrompt jp-InputArea-prompt">
</div><div class="jp-RenderedHTMLCommon jp-RenderedMarkdown jp-MarkdownOutput" data-mime-type="text/markdown">
<h2 id="%F0%9F%93%9D-Step-5-%E2%80%94-My-Key-Findings-&amp;-Observations">📝 Step 5 — My Key Findings &amp; Observations<a class="anchor-link" href="#%F0%9F%93%9D-Step-5-%E2%80%94-My-Key-Findings-&amp;-Observations">¶</a></h2>
</div>
</div>
</div>
</div><div class="jp-Cell jp-CodeCell jp-Notebook-cell" id="cell-id=2979ca27">
<div class="jp-Cell-inputWrapper" tabindex="0">
<div class="jp-Collapser jp-InputCollapser jp-Cell-inputCollapser">
</div>
<div class="jp-InputArea jp-Cell-inputArea">
<div class="jp-InputPrompt jp-InputArea-prompt">In [10]:</div>
<div class="jp-CodeMirrorEditor jp-Editor jp-InputArea-editor" data-type="inline">
<div class="cm-editor cm-s-jupyter">
<div class="highlight hl-ipython3"><pre><span></span><span class="c1"># Final summary of findings</span>
<span class="n">total_sales</span>  <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span>
<span class="n">total_profit</span> <span class="o">=</span> <span class="n">df</span><span class="p">[</span><span class="s1">'Profit'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span>
<span class="n">margin</span>       <span class="o">=</span> <span class="n">total_profit</span> <span class="o">/</span> <span class="n">total_sales</span> <span class="o">*</span> <span class="mi">100</span>
<span class="n">top_cat</span>      <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Category'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">idxmax</span><span class="p">()</span>
<span class="n">top_region</span>   <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Region'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">idxmax</span><span class="p">()</span>
<span class="n">best_month</span>   <span class="o">=</span> <span class="n">df</span><span class="o">.</span><span class="n">groupby</span><span class="p">(</span><span class="s1">'Month Name'</span><span class="p">)[</span><span class="s1">'Sales'</span><span class="p">]</span><span class="o">.</span><span class="n">sum</span><span class="p">()</span><span class="o">.</span><span class="n">idxmax</span><span class="p">()</span>

<span class="nb">print</span><span class="p">(</span><span class="s2">"="</span> <span class="o">*</span> <span class="mi">50</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"  FINAL RESULTS"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"="</span> <span class="o">*</span> <span class="mi">50</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Total Revenue    : $</span><span class="si">{</span><span class="n">total_sales</span><span class="si">:</span><span class="s2">,.2f</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Total Profit     : $</span><span class="si">{</span><span class="n">total_profit</span><span class="si">:</span><span class="s2">,.2f</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Profit Margin    : </span><span class="si">{</span><span class="n">margin</span><span class="si">:</span><span class="s2">.1f</span><span class="si">}</span><span class="s2">%"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Best Category    : </span><span class="si">{</span><span class="n">top_cat</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Best Region      : </span><span class="si">{</span><span class="n">top_region</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="sa">f</span><span class="s2">"  Best Sales Month : </span><span class="si">{</span><span class="n">best_month</span><span class="si">}</span><span class="s2">"</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"="</span> <span class="o">*</span> <span class="mi">50</span><span class="p">)</span>
<span class="nb">print</span><span class="p">(</span><span class="s2">"""</span>
<span class="s2">  1. Technology earns the most revenue (~$399K).</span>
<span class="s2">     Phones and Copiers are the top sub-categories.</span>

<span class="s2">  2. Sales peak in Q4 (Oct-Dec) every year.</span>
<span class="s2">     Reason: Festive season buying.</span>

<span class="s2">  3. Discounts above 40</span><span class="si">% c</span><span class="s2">ause negative profit.</span>
<span class="s2">     Recommendation: Keep discounts below 20%.</span>

<span class="s2">  4. West region is the best performer.</span>

<span class="s2">  5. Consumer segment has the most orders.</span>
<span class="s2">"""</span><span class="p">)</span>
</pre></div>
</div>
</div>
</div>
</div>
<div class="jp-Cell-outputWrapper">
<div class="jp-Collapser jp-OutputCollapser jp-Cell-outputCollapser">
</div>
<div class="jp-OutputArea jp-Cell-outputArea">
<div class="jp-OutputArea-child">
<div class="jp-OutputPrompt jp-OutputArea-prompt"></div>
<div class="jp-RenderedText jp-OutputArea-output" data-mime-type="text/plain" tabindex="0">
<pre>==================================================
  FINAL RESULTS
==================================================
  Total Revenue    : $711,545.64
  Total Profit     : $30,134.06
  Profit Margin    : 4.2%
  Best Category    : Technology
  Best Region      : West
  Best Sales Month : Dec
==================================================

  1. Technology earns the most revenue (~$399K).
     Phones and Copiers are the top sub-categories.

  2. Sales peak in Q4 (Oct-Dec) every year.
     Reason: Festive season buying.

  3. Discounts above 40% cause negative profit.
     Recommendation: Keep discounts below 20%.

  4. West region is the best performer.

  5. Consumer segment has the most orders.

</pre>
</div>
</div>
</div>
</div>
</div>
</main>
</body>
</html>
